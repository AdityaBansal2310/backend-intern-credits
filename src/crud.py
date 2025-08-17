from sqlalchemy.orm import Session
from sqlalchemy import update, text
from datetime import datetime, timezone
from . import models, schemas

def get_user(db: Session, user_id: int):
    return db.get(models.User, user_id)

def create_user(db: Session, payload: schemas.UserCreate):
    user = models.User(user_id=payload.user_id, email=payload.email, name=payload.name)
    db.add(user)
    credit = models.Credit(user_id=payload.user_id, credits=0)
    db.add(credit)
    db.commit()
    db.refresh(user)
    return user

def get_credit(db: Session, user_id: int):
    return db.get(models.Credit, user_id)

def ensure_credit_row(db: Session, user_id: int):
    credit = get_credit(db, user_id)
    if not credit:
        credit = models.Credit(user_id=user_id, credits=0)
        db.add(credit)
        db.commit()
        db.refresh(credit)
    return credit

def add_credits(db: Session, user_id: int, amount: int):
    ensure_credit_row(db, user_id)
    stmt = (
        update(models.Credit)
        .where(models.Credit.user_id == user_id)
        .values(credits=models.Credit.credits + amount, last_updated=datetime.now(timezone.utc))
        .execution_options(synchronize_session="fetch")
    )
    db.execute(stmt)
    db.commit()
    return get_credit(db, user_id)

def deduct_credits(db: Session, user_id: int, amount: int):
    credit = ensure_credit_row(db, user_id)
    if credit.credits - amount < 0:
        return None
    stmt = (
        update(models.Credit)
        .where(models.Credit.user_id == user_id)
        .values(credits=models.Credit.credits - amount, last_updated=datetime.now(timezone.utc))
        .execution_options(synchronize_session="fetch")
    )
    db.execute(stmt)
    db.commit()
    return get_credit(db, user_id)

def reset_credits(db: Session, user_id: int):
    ensure_credit_row(db, user_id)
    stmt = (
        update(models.Credit)
        .where(models.Credit.user_id == user_id)
        .values(credits=0, last_updated=datetime.now(timezone.utc))
        .execution_options(synchronize_session="fetch")
    )
    db.execute(stmt)
    db.commit()
    return get_credit(db, user_id)

def run_daily_increment(db: Session, amount: int = 5):
    stmt = (
        update(models.Credit)
        .values(credits=models.Credit.credits + amount, last_updated=datetime.now(timezone.utc))
        .execution_options(synchronize_session=False)
    )
    db.execute(stmt)
    db.commit()

def execute_ddl(db: Session, ddl: str):
    db.execute(text(ddl))
    db.commit()

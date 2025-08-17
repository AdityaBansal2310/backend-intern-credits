from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from .database import get_db
from .models import User

def db_dep(db: Session = Depends(get_db)):
    return db

def ensure_user_exists(user_id: int, db: Session):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found. Create the user first."
        )
    return user

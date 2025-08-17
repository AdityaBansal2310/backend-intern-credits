from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .database import Base, engine
from . import models, schemas, crud
from .deps import db_dep, ensure_user_exists
from .background import start_scheduler, shutdown_scheduler
from .utils.ddl_guard import is_safe_ddl

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LawVriksh Credit Management API",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json"
)

@app.on_event("startup")
def on_startup():
    start_scheduler()

@app.on_event("shutdown")
def on_shutdown():
    shutdown_scheduler()

@app.post("/api/users", response_model=schemas.UserOut, status_code=201)
def create_user(payload: schemas.UserCreate, db: Session = Depends(db_dep)):
    if crud.get_user(db, payload.user_id):
        raise HTTPException(status_code=409, detail="user_id already exists")
    return crud.create_user(db, payload)

@app.get("/api/credits/{user_id}", response_model=schemas.CreditOut)
def get_credits(user_id: int, db: Session = Depends(db_dep)):
    ensure_user_exists(user_id, db)
    credit = crud.get_credit(db, user_id)
    if not credit:
        credit = crud.ensure_credit_row(db, user_id)
    return credit

@app.post("/api/credits/{user_id}/add", response_model=schemas.CreditOut)
def add_credits(user_id: int, body: schemas.AmountIn, db: Session = Depends(db_dep)):
    ensure_user_exists(user_id, db)
    updated = crud.add_credits(db, user_id, body.amount)
    return updated

@app.post("/api/credits/{user_id}/deduct", response_model=schemas.CreditOut)
def deduct_credits(user_id: int, body: schemas.AmountIn, db: Session = Depends(db_dep)):
    ensure_user_exists(user_id, db)
    updated = crud.deduct_credits(db, user_id, body.amount)
    if updated is None:
        raise HTTPException(status_code=400, detail="Insufficient balance. Cannot go negative.")
    return updated

@app.patch("/api/credits/{user_id}/reset", response_model=schemas.CreditOut)
def reset_credits(user_id: int, db: Session = Depends(db_dep)):
    ensure_user_exists(user_id, db)
    updated = crud.reset_credits(db, user_id)
    return updated

@app.post("/api/schema/update")
def update_schema(body: schemas.DDLRequest, db: Session = Depends(db_dep)):
    ddl = body.ddl.strip()
    if not is_safe_ddl(ddl):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="DDL not allowed. Only ALTER TABLE on users/credits and CREATE/DROP INDEX are permitted."
        )
    crud.execute_ddl(db, ddl)
    return {"status": "ok", "applied": ddl}

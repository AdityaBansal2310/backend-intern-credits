from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    user_id: int = Field(..., ge=1)
    email: EmailStr
    name: str

class UserOut(BaseModel):
    user_id: int
    email: EmailStr
    name: str

    class Config:
        from_attributes = True

class CreditOut(BaseModel):
    user_id: int
    credits: int
    last_updated: datetime

    class Config:
        from_attributes = True

class AmountIn(BaseModel):
    amount: int = Field(..., gt=0)

class DDLRequest(BaseModel):
    ddl: str

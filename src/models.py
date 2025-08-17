from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    user_id = Column(BigInteger, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)

    credit = relationship("Credit", uselist=False, back_populates="user", cascade="all, delete-orphan")

class Credit(Base):
    __tablename__ = "credits"
    user_id = Column(BigInteger, ForeignKey("users.user_id"), primary_key=True)
    credits = Column(Integer, nullable=False, default=0)
    last_updated = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    user = relationship("User", back_populates="credit")

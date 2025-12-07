from sqlalchemy import Column, Integer, String
from database import Base

class Account(Base):
    __tablename__ = "account"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True)
    password = Column(String(255))
    role = Column(String(50), default="admin")

from sqlalchemy import Column, Integer, String
from database import Base

class Employee(Base):
    __tablename__ = "employee"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(255))
    phone = Column(String(20))
    position = Column(String(100))

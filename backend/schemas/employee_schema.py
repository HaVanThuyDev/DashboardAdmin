from pydantic import BaseModel
from typing import Optional

class EmployeeBase(BaseModel):
    full_name: str
    phone: Optional[str] = None
    position: Optional[str] = None

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    position: Optional[str] = None

class EmployeeResponse(EmployeeBase):
    id: int

    class Config:
        orm_mode = True

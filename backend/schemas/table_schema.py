from pydantic import BaseModel
from typing import Optional

class TableBase(BaseModel):
    table_name: str
    status: Optional[str] = "free"

class TableCreate(TableBase):
    pass

class TableUpdate(BaseModel):
    table_name: Optional[str] = None
    status: Optional[str] = None

class TableResponse(TableBase):
    id: int

    class Config:
        orm_mode = True

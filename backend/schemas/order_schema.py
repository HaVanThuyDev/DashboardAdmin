from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class OrderDetailBase(BaseModel):
    product_id: int
    quantity: int
    price: int

class OrderDetailResponse(OrderDetailBase):
    id: int

    class Config:
        orm_mode = True

class OrderBase(BaseModel):
    table_id: int

class OrderCreate(OrderBase):
    start_time: Optional[datetime] = None

class OrderUpdate(BaseModel):
    end_time: Optional[datetime] = None
    total_time_minutes: Optional[int] = None
    total_price: Optional[int] = None

class OrderResponse(BaseModel):
    id: int
    table_id: int
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    total_time_minutes: Optional[int]
    total_price: Optional[int]
    
    details: List[OrderDetailResponse] = []

    class Config:
        orm_mode = True

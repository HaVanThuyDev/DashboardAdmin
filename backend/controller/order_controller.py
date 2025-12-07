from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_all(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return OrderService(db).get_all(skip, limit)

@router.get("/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    result = OrderService(db).get_by_id(id)
    if not result:
        raise HTTPException(404, "Không tìm thấy hóa đơn")
    return result

@router.post("/start")
def start_table(table_id: int, db: Session = Depends(get_db)):
    order = OrderService(db).start_table(table_id)
    if not order:
        raise HTTPException(400, "Không thể bắt đầu bàn")
    return order

@router.post("/{order_id}/add-item")
def add_item(order_id: int, product_id: int, qty: int, db: Session = Depends(get_db)):
    detail = OrderService(db).add_item(order_id, product_id, qty)
    if not detail:
        raise HTTPException(400, "Không thể thêm món")
    return detail

@router.post("/{order_id}/checkout")
def checkout(order_id: int, db: Session = Depends(get_db)):
    order = OrderService(db).checkout(order_id)
    if not order:
        raise HTTPException(400, "Không thể thanh toán")
    return order

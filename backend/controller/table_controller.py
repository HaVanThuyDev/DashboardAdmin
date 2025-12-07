from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from services.table_service import TableService

# 🔥 Import các model để dùng trong stop_table
from model.table import BilliardTable
from model.order import Order

from datetime import datetime

router = APIRouter(prefix="/tables", tags=["Tables"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def list_all(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return TableService(db).get_all(skip, limit)


@router.get("/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    result = TableService(db).get_by_id(id)
    if not result:
        raise HTTPException(404, "Không tìm thấy bàn")
    return result


@router.post("/")
def create(payload: dict, db: Session = Depends(get_db)):
    return TableService(db).create(payload)


@router.put("/{id}")
def update(id: int, payload: dict, db: Session = Depends(get_db)):
    result = TableService(db).update(id, payload)
    if not result:
        raise HTTPException(404, "Không tìm thấy bàn")
    return result


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    ok = TableService(db).delete(id)
    if not ok:
        raise HTTPException(404, "Không tìm thấy bàn")
    return {"message": "Xóa thành công"}

@router.post("/{table_id}/stop")
def stop_table(table_id: int, db: Session = Depends(get_db)):

    table: BilliardTable = db.query(BilliardTable).filter(BilliardTable.id == table_id).first()

    if not table:
        raise HTTPException(404, "Bàn không tồn tại")

    if table.current_order_id is None:
        raise HTTPException(400, "Bàn không có order đang hoạt động")

    order: Order = db.query(Order).filter(Order.id == table.current_order_id).first()

    if not order:
        raise HTTPException(404, "Order không tồn tại")
    order.end_time = datetime.utcnow()
    hours = (order.end_time - order.start_time).total_seconds() / 3600
    hour_price = 50000 

    order.total_price = int(hours * hour_price)
    table.status = "free"
    table.start_time = None
    table.current_order_id = None

    db.commit()

    return {
        "message": "Kết thúc bàn thành công",
        "total_price": order.total_price,
        "played_hours": round(hours, 2)
    }

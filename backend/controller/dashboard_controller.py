from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import SessionLocal
from model.order import Order
from model.table import BilliardTable

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def dashboard_stats(db: Session = Depends(get_db)):
    total_orders = db.query(func.count(Order.id)).scalar() or 0
    total_tables = db.query(func.count(BilliardTable.id)).scalar() or 0
    total_revenue = db.query(func.sum(Order.total_price)).scalar() or 0

    return {
        "total_orders": total_orders,
        "total_tables": total_tables,
        "total_revenue": total_revenue,
    }

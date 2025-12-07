from sqlalchemy.orm import Session
from model.order import Order
from model.order_detail import OrderDetail
from model.table import BilliardTable
from model.product import Product
from datetime import datetime

HOURLY_RATE = 80000  

class OrderService:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip=0, limit=20):
        query = self.db.query(Order)
        return {"total": query.count(), "items": query.offset(skip).limit(limit).all()}

    def get_by_id(self, id: int):
        return self.db.query(Order).filter(Order.id == id).first()

    def start_table(self, table_id: int):
        table = self.db.query(BilliardTable).filter(BilliardTable.id == table_id).first()
        if not table:
            return None

        table.status = "busy"

        order = Order(
            table_id=table_id,
            start_time=datetime.now(),
            end_time=None,
            total_time_minutes=0,
            total_price=0
        )
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

 
    def add_item(self, order_id: int, product_id: int, qty: int):
        product = self.db.query(Product).filter(Product.id == product_id).first()
        if not product:
            return None

        detail = OrderDetail(
            order_id=order_id,
            product_id=product_id,
            quantity=qty,
            price=product.price
        )

        self.db.add(detail)
        self.db.commit()
        self.db.refresh(detail)
        return detail


    def checkout(self, order_id: int):
        order = self.get_by_id(order_id)
        if not order:
            return None

        order.end_time = datetime.now()
        diff = order.end_time - order.start_time
        minutes = int(diff.total_seconds() / 60)
        order.total_time_minutes = minutes

        order_money = (minutes / 60) * HOURLY_RATE

        service_money = sum([item.quantity * item.price for item in order.details])

        order.total_price = int(order_money + service_money)

        # update status table
        table = self.db.query(BilliardTable).filter(BilliardTable.id == order.table_id).first()
        table.status = "free"

        self.db.commit()
        self.db.refresh(order)
        return order

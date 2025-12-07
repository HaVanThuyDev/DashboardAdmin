from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class BilliardTable(Base):
    __tablename__ = "billiard_table"

    id = Column(Integer, primary_key=True, index=True)
    table_name = Column(String(100), nullable=False)
    status = Column(String(20), default="free")
    start_time = Column(DateTime, nullable=True)

    current_order_id = Column(Integer, ForeignKey("orders.id"), nullable=True)

    orders = relationship(
        "Order",
        back_populates="table",
        foreign_keys="Order.table_id"   # 👈 dùng FK từ bảng Order
    )


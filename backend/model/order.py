from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    table_id = Column(Integer, ForeignKey("billiard_table.id"))

    start_time = Column(DateTime, nullable=True)
    end_time = Column(DateTime, nullable=True)
    total_time_minutes = Column(Integer, default=0)
    total_price = Column(Integer, default=0)

    details = relationship("OrderDetail", back_populates="order")

    table = relationship(
        "BilliardTable",
        back_populates="orders",
        foreign_keys=[table_id]       # 👈 chỉ định rõ FK nào dùng cho quan hệ này
    )

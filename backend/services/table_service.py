from sqlalchemy.orm import Session
from model.table import BilliardTable

class TableService:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip=0, limit=20):
        query = self.db.query(BilliardTable)
        return {"total": query.count(), "items": query.offset(skip).limit(limit).all()}

    def get_by_id(self, id: int):
        return self.db.query(BilliardTable).filter(BilliardTable.id == id).first()

    def create(self, payload: dict):
        obj = BilliardTable(**payload)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, payload: dict):
        obj = self.get_by_id(id)
        if not obj:
            return None

        for k, v in payload.items():
            setattr(obj, k, v)

        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete(self, id: int):
        obj = self.get_by_id(id)
        if not obj:
            return False

        self.db.delete(obj)
        self.db.commit()
        return True

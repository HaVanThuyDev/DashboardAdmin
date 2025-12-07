from sqlalchemy.orm import Session
from model.account import Account
import bcrypt

class AccountService:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip=0, limit=20):
        query = self.db.query(Account)
        total = query.count()
        items = query.offset(skip).limit(limit).all()
        return {"total": total, "items": items}
    
    def get_by_id(self, id: int):
        return self.db.query(Account).filter(Account.id == id).first()

    def create(self, payload: dict):
        hashed = bcrypt.hashpw(payload['password'].encode(), bcrypt.gensalt()).decode()
        payload['password'] = hashed

        obj = Account(**payload)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, id: int, payload: dict):
        obj = self.get_by_id(id)
        if not obj:
            return None

        if "password" in payload:
            payload["password"] = bcrypt.hashpw(payload['password'].encode(), bcrypt.gensalt()).decode()

        for key, value in payload.items():
            setattr(obj, key, value)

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

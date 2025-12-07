from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from services.account_service import AccountService

router = APIRouter(prefix="/accounts", tags=["Accounts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_all(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return AccountService(db).get_all(skip, limit)

@router.get("/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    result = AccountService(db).get_by_id(id)
    if not result:
        raise HTTPException(404, "Không tìm thấy tài khoản")
    return result

@router.post("/")
def create(payload: dict, db: Session = Depends(get_db)):
    return AccountService(db).create(payload)

@router.put("/{id}")
def update(id: int, payload: dict, db: Session = Depends(get_db)):
    result = AccountService(db).update(id, payload)
    if not result:
        raise HTTPException(404, "Không tìm thấy tài khoản")
    return result

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    result = AccountService(db).delete(id)
    if not result:
        raise HTTPException(404, "Không tìm thấy tài khoản")
    return {"message": "Xóa thành công"}

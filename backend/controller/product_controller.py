from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_all(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return ProductService(db).get_all(skip, limit)

@router.get("/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    result = ProductService(db).get_by_id(id)
    if not result:
        raise HTTPException(404, "Không tìm thấy sản phẩm")
    return result

@router.post("/")
def create(payload: dict, db: Session = Depends(get_db)):
    return ProductService(db).create(payload)

@router.put("/{id}")
def update(id: int, payload: dict, db: Session = Depends(get_db)):
    result = ProductService(db).update(id, payload)
    if not result:
        raise HTTPException(404, "Không tìm thấy sản phẩm")
    return result

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    ok = ProductService(db).delete(id)
    if not ok:
        raise HTTPException(404, "Không tìm thấy sản phẩm")
    return {"message": "Xóa thành công"}

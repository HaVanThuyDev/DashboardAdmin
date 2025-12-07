from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_all(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return EmployeeService(db).get_all(skip, limit)

@router.get("/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    emp = EmployeeService(db).get_by_id(id)
    if not emp:
        raise HTTPException(404, "Không tìm thấy nhân viên")
    return emp

@router.post("/")
def create(payload: dict, db: Session = Depends(get_db)):
    return EmployeeService(db).create(payload)

@router.put("/{id}")
def update(id: int, payload: dict, db: Session = Depends(get_db)):
    emp = EmployeeService(db).update(id, payload)
    if not emp:
        raise HTTPException(404, "Không tìm thấy nhân viên")
    return emp

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    ok = EmployeeService(db).delete(id)
    if not ok:
        raise HTTPException(404, "Không tìm thấy nhân viên")
    return {"message": "Xóa thành công"}

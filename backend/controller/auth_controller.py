from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from services.auth_service import AuthService
from schemas.account_schema import LoginSchema, RegisterSchema, RegisterResponse
from database import SessionLocal
from model.account import Account

router = APIRouter(prefix="/auth", tags=["Auth"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ===========================
# LOGIN
# ===========================
@router.post("/login")
def login(request: LoginSchema, db: Session = Depends(get_db)):
    auth = AuthService()

    print(">>> Received username:", request.username)
    print(">>> Received password:", request.password)

    # Kiểm tra user tồn tại
    user = db.query(Account).filter(Account.username == request.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="Username không tồn tại")

    # Kiểm tra mật khẩu
    if not auth.verify(request.password, user.password):
        raise HTTPException(status_code=400, detail="Sai mật khẩu")

    # Tạo token
    token = auth.create_token({"id": user.id})

    return {
        "token": token,
        "user": user.username,
        "role": user.role if hasattr(user, "role") else None
    }


# ===========================
# REGISTER
# ===========================
@router.post("/register", response_model=RegisterResponse)
def register(request: RegisterSchema, db: Session = Depends(get_db)):
    auth = AuthService()

    # Gọi service tạo tài khoản
    new_user, error = auth.register(
        db=db,
        username=request.username,
        password=request.password,
        role=request.role
    )

    # Nếu username trùng → báo lỗi
    if error:
        raise HTTPException(status_code=400, detail=error)

    return new_user

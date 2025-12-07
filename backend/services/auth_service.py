from datetime import datetime, timedelta
from jose import jwt
import bcrypt
from sqlalchemy.orm import Session
from model.account import Account
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_HOURS


class AuthService:

    # ==========================
    # HASH PASSWORD
    # ==========================
    def hash(self, password: str) -> str:
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    # ==========================
    # VERIFY PASSWORD
    # ==========================
    def verify(self, password: str, hashed: str) -> bool:
        if isinstance(hashed, bytes):
            hashed = hashed.decode()
        return bcrypt.checkpw(password.encode(), hashed.encode())

    # ==========================
    # CREATE TOKEN
    # ==========================
    def create_token(self, data: dict):
        to_encode = data.copy()
        to_encode["exp"] = datetime.utcnow() + timedelta(hours=ACCESS_TOKEN_EXPIRE_HOURS)
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    # ==========================
    # REGISTER ACCOUNT
    # ==========================
    def register(self, db: Session, username: str, password: str, role: str = "staff"):
        # Check username exists
        existing = db.query(Account).filter(Account.username == username).first()
        if existing:
            return None, "Username đã tồn tại"

        # Hash password
        hashed_pass = self.hash(password)

        # Create new user
        new_user = Account(
            username=username,
            password=hashed_pass,
            role=role
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user, None

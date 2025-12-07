from pydantic import BaseModel
from typing import Optional

# ============================
# BASE SCHEMA
# ============================
class AccountBase(BaseModel):
    username: str
    role: Optional[str] = "admin"


# ============================
# CREATE
# ============================
class AccountCreate(AccountBase):
    password: str


# ============================
# UPDATE
# ============================
class AccountUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None


# ============================
# RESPONSE
# ============================
class AccountResponse(AccountBase):
    id: int

    class Config:
        orm_mode = True


# ============================
# LOGIN SCHEMA (QUAN TRỌNG)
# ============================
class LoginSchema(BaseModel):
    username: str
    password: str
class RegisterSchema(BaseModel):
    username: str
    password: str
    role: Optional[str] = "staff"


class RegisterResponse(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        from_attributes = True

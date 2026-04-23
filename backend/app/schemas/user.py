from pydantic import BaseModel, EmailStr
from typing import Optional
from typing import Literal

class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None
    role: Literal[
        "super_admin",
        "facility_manager",
        "doctor",
        "nurse",
        "support_staff",
        "family",
        "resident",
        "billing_admin"
    ]

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True
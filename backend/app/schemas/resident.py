from pydantic import BaseModel
from datetime import date
from typing import Optional

class ResidentBase(BaseModel):
    full_name: str
    date_of_birth: date
    gender: str
    room_number: Optional[str] = None
    emergency_contact: Optional[str] = None
    emergency_phone: Optional[str] = None
    medical_conditions: Optional[str] = None
    allergies: Optional[str] = None


class ResidentCreate(ResidentBase):
    pass


class ResidentOut(ResidentBase):
    id: int
    status: str

    class Config:
        from_attributes = True
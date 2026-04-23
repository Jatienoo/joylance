from pydantic import BaseModel
from typing import Optional

# -------- CARE PLAN --------
class CarePlanCreate(BaseModel):
    resident_id: int
    plan_details: str

class CarePlanOut(CarePlanCreate):
    id: int

    class Config:
        from_attributes = True


# -------- VITALS --------
class VitalCreate(BaseModel):
    resident_id: int
    temperature: Optional[float] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None

class VitalOut(VitalCreate):
    id: int

    class Config:
        from_attributes = True


# -------- MEDICAL NOTE --------
class MedicalNoteCreate(BaseModel):
    resident_id: int
    note: str

class MedicalNoteOut(MedicalNoteCreate):
    id: int

    class Config:
        from_attributes = True
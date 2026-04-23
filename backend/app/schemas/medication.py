from pydantic import BaseModel
from typing import Optional
from datetime import time

# -------- MEDICATION --------
class MedicationCreate(BaseModel):
    resident_id: int
    name: str
    dosage: str
    instructions: Optional[str] = None

class MedicationOut(MedicationCreate):
    id: int

    class Config:
        from_attributes = True


# -------- SCHEDULE --------
class ScheduleCreate(BaseModel):
    medication_id: int
    time: time

class ScheduleOut(ScheduleCreate):
    id: int

    class Config:
        from_attributes = True


# -------- LOG --------
class MedicationLogCreate(BaseModel):
    medication_id: int
    status: str  # given / missed / refused

class MedicationLogOut(MedicationLogCreate):
    id: int

    class Config:
        from_attributes = True
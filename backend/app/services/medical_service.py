from sqlalchemy.orm import Session
from app.models.care_plan import CarePlan
from app.models.vital import Vital
from app.models.medical_note import MedicalNote


# -------- CARE PLAN --------
def create_care_plan(db: Session, data):
    obj = CarePlan(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_care_plans(db: Session, resident_id: int):
    return db.query(CarePlan).filter(CarePlan.resident_id == resident_id).all()


# -------- VITALS --------
def create_vital(db: Session, data):
    obj = Vital(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_vitals(db: Session, resident_id: int):
    return db.query(Vital).filter(Vital.resident_id == resident_id).all()


# -------- MEDICAL NOTES --------
def create_note(db: Session, data):
    obj = MedicalNote(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_notes(db: Session, resident_id: int):
    return db.query(MedicalNote).filter(MedicalNote.resident_id == resident_id).all()
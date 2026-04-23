from sqlalchemy.orm import Session
from app.models.resident import Resident
from app.schemas.resident import ResidentCreate


def create_resident(db: Session, data: ResidentCreate):
    resident = Resident(**data.dict())
    db.add(resident)
    db.commit()
    db.refresh(resident)
    return resident


def get_residents(db: Session):
    return db.query(Resident).all()


def get_resident_by_id(db: Session, resident_id: int):
    return db.query(Resident).filter(Resident.id == resident_id).first()
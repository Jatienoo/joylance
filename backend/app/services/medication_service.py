from sqlalchemy.orm import Session
from app.models.medication import Medication
from app.models.medication_schedule import MedicationSchedule
from app.models.medication_log import MedicationLog
from app.services.notification_service import create_notification
from app.models.user import User

def create_log(db: Session, data):
    obj = MedicationLog(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)

    # 🔔 Notify doctors
    doctors = db.query(User).filter(User.role == "doctor").all()

    for doc in doctors:
        create_notification(
            db,
            user_id=doc.id,
            title="Medication Update",
            message=f"Medication {obj.medication_id} was {obj.status}"
        )

    return obj

# -------- MEDICATION --------
def create_medication(db: Session, data):
    obj = Medication(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_medications_by_resident(db: Session, resident_id: int):
    return db.query(Medication).filter(Medication.resident_id == resident_id).all()


# -------- SCHEDULE --------
def create_schedule(db: Session, data):
    obj = MedicationSchedule(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_schedules(db: Session, medication_id: int):
    return db.query(MedicationSchedule).filter(MedicationSchedule.medication_id == medication_id).all()


# -------- LOG --------
def create_log(db: Session, data):
    obj = MedicationLog(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_logs(db: Session, medication_id: int):
    return db.query(MedicationLog).filter(MedicationLog.medication_id == medication_id).all()
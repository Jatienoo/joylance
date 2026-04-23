from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.core.roles import require_roles
from app.models.user import User

from app.schemas.medication import (
    MedicationCreate, MedicationOut,
    ScheduleCreate, ScheduleOut,
    MedicationLogCreate, MedicationLogOut
)

from app.services.medication_service import (
    create_medication, get_medications_by_resident,
    create_schedule, get_schedules,
    create_log, get_logs
)

router = APIRouter(prefix="/medications", tags=["Medications"])


# -------- MEDICATION --------
@router.post("/", response_model=MedicationOut)
def add_medication(
    data: MedicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor"]))
):
    return create_medication(db, data)


@router.get("/{resident_id}", response_model=list[MedicationOut])
def list_medications(
    resident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse"]))
):
    return get_medications_by_resident(db, resident_id)


# -------- SCHEDULE --------
@router.post("/schedule", response_model=ScheduleOut)
def add_schedule(
    data: ScheduleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor"]))
):
    return create_schedule(db, data)


@router.get("/schedule/{medication_id}", response_model=list[ScheduleOut])
def list_schedule(
    medication_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse"]))
):
    return get_schedules(db, medication_id)


# -------- LOG --------
@router.post("/log", response_model=MedicationLogOut)
def log_medication(
    data: MedicationLogCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["nurse"]))
):
    return create_log(db, data)


@router.get("/log/{medication_id}", response_model=list[MedicationLogOut])
def list_logs(
    medication_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse"]))
):
    return get_logs(db, medication_id)
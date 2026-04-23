from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.core.roles import require_roles
from app.models.user import User

from app.schemas.medical import (
    CarePlanCreate, CarePlanOut,
    VitalCreate, VitalOut,
    MedicalNoteCreate, MedicalNoteOut
)

from app.services.medical_service import (
    create_care_plan, get_care_plans,
    create_vital, get_vitals,
    create_note, get_notes
)

router = APIRouter(prefix="/medical", tags=["Medical"])


# -------- CARE PLAN --------
@router.post("/care-plan", response_model=CarePlanOut)
def add_care_plan(
    data: CarePlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse"]))
):
    return create_care_plan(db, data)


@router.get("/care-plan/{resident_id}", response_model=list[CarePlanOut])
def list_care_plans(
    resident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse", "facility_manager"]))
):
    return get_care_plans(db, resident_id)


# -------- VITALS --------
@router.post("/vitals", response_model=VitalOut)
def add_vital(
    data: VitalCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["nurse", "doctor"]))
):
    return create_vital(db, data)


@router.get("/vitals/{resident_id}", response_model=list[VitalOut])
def list_vitals(
    resident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse"]))
):
    return get_vitals(db, resident_id)


# -------- NOTES --------
@router.post("/notes", response_model=MedicalNoteOut)
def add_note(
    data: MedicalNoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor"]))
):
    return create_note(db, data)


@router.get("/notes/{resident_id}", response_model=list[MedicalNoteOut])
def list_notes(
    resident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["doctor", "nurse"]))
):
    return get_notes(db, resident_id)
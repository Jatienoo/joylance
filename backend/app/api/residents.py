from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.schemas.resident import ResidentCreate, ResidentOut
from app.services.resident_service import (
    create_resident,
    get_residents,
    get_resident_by_id
)
from app.core.roles import require_roles
from app.models.user import User

router = APIRouter(prefix="/residents", tags=["Residents"])


# ✅ Create resident
@router.post("/", response_model=ResidentOut)
def add_resident(
    data: ResidentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([
        "super_admin",
        "facility_manager",
        "doctor",
        "nurse"
    ]))
):
    return create_resident(db, data)


# ✅ List residents
@router.get("/", response_model=list[ResidentOut])
def list_residents(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([
        "super_admin",
        "facility_manager",
        "doctor",
        "nurse",
        "support_staff"
    ]))
):
    return get_residents(db)


# ✅ Get single resident
@router.get("/{resident_id}", response_model=ResidentOut)
def get_resident(
    resident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([
        "super_admin",
        "facility_manager",
        "doctor",
        "nurse",
        "support_staff",
        "family"
    ]))
):
    resident = get_resident_by_id(db, resident_id)

    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")

    return resident
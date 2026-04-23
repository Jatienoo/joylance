from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date

from app.db.deps import get_db
from app.models import Resident, User, MedicationLog, Vital

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# ✅ STATS ENDPOINT
@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    residents = db.query(func.count(Resident.id)).scalar()
    staff = db.query(func.count(User.id)).scalar()

    today = date.today()

    meds_today = db.query(func.count(MedicationLog.id)).filter(
        func.date(MedicationLog.administered_at) == today
    ).scalar()

    return {
        "residents": residents or 0,
        "staff": staff or 0,
        "medications_today": meds_today or 0
    }


# ✅ VITALS TREND ENDPOINT
@router.get("/vitals-trend")
def get_vitals_trend(db: Session = Depends(get_db)):
    results = (
        db.query(
            func.date(Vital.recorded_at).label("date"),
            func.avg(Vital.temperature).label("temperature"),
            func.avg(Vital.heart_rate).label("heart_rate"),
        )
        .group_by(func.date(Vital.recorded_at))
        .order_by(func.date(Vital.recorded_at))
        .all()
    )

    return [
        {
            "date": str(r.date),
            "temperature": float(r.temperature or 0),
            "heart_rate": float(r.heart_rate or 0),
        }
        for r in results
    ]
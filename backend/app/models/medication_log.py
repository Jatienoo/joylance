from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from sqlalchemy.sql import func
from app.db.session import Base

class MedicationLog(Base):
    __tablename__ = "medication_logs"

    id = Column(Integer, primary_key=True, index=True)

    medication_id = Column(Integer, ForeignKey("medications.id"), nullable=False)

    status = Column(String, default="given")  # given / missed / refused

    administered_at = Column(DateTime(timezone=True), server_default=func.now())
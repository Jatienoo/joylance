from sqlalchemy import Column, Integer, Text, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.db.session import Base

class MedicalNote(Base):
    __tablename__ = "medical_notes"

    id = Column(Integer, primary_key=True, index=True)

    resident_id = Column(Integer, ForeignKey("residents.id"), nullable=False)

    note = Column(Text, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
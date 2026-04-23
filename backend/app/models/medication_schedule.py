from sqlalchemy import Column, Integer, Time, ForeignKey
from app.db.session import Base

class MedicationSchedule(Base):
    __tablename__ = "medication_schedules"

    id = Column(Integer, primary_key=True, index=True)

    medication_id = Column(Integer, ForeignKey("medications.id"), nullable=False)

    time = Column(Time, nullable=False)
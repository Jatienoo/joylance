from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String
from sqlalchemy.sql import func
from app.db.session import Base

class Vital(Base):
    __tablename__ = "vitals"

    id = Column(Integer, primary_key=True, index=True)

    resident_id = Column(Integer, ForeignKey("residents.id"), nullable=False)

    temperature = Column(Float, nullable=True)
    blood_pressure = Column(String, nullable=True)
    heart_rate = Column(Integer, nullable=True)

    recorded_at = Column(DateTime(timezone=True), server_default=func.now())
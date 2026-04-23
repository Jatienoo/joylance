from sqlalchemy import Column, Integer, Text, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.db.session import Base

class CarePlan(Base):
    __tablename__ = "care_plans"

    id = Column(Integer, primary_key=True, index=True)

    resident_id = Column(Integer, ForeignKey("residents.id"), nullable=False)

    plan_details = Column(Text, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
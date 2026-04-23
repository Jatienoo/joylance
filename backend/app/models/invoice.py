from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.db.session import Base

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)

    resident_id = Column(Integer, ForeignKey("residents.id"), nullable=False)

    amount = Column(Float, nullable=False)
    status = Column(String, default="pending")  # pending / paid / overdue

    due_date = Column(DateTime, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
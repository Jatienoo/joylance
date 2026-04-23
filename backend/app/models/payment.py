from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String
from sqlalchemy.sql import func
from app.db.session import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)

    amount = Column(Float, nullable=False)
    method = Column(String, nullable=True)  # card / cash / insurance

    paid_at = Column(DateTime(timezone=True), server_default=func.now())
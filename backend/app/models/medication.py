from sqlalchemy import Column, Integer, String, ForeignKey, Text
from app.db.session import Base

class Medication(Base):
    __tablename__ = "medications"

    id = Column(Integer, primary_key=True, index=True)

    resident_id = Column(Integer, ForeignKey("residents.id"), nullable=False)

    name = Column(String, nullable=False)
    dosage = Column(String, nullable=False)
    instructions = Column(Text, nullable=True)
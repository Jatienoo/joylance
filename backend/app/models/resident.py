from sqlalchemy import Column, Integer, String, Date, Text
from app.db.session import Base

class Resident(Base):
    __tablename__ = "residents"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String, nullable=False)
    date_of_birth = Column(Date, nullable=False)
    gender = Column(String, nullable=False)

    room_number = Column(String, nullable=True)

    emergency_contact = Column(String, nullable=True)
    emergency_phone = Column(String, nullable=True)

    medical_conditions = Column(Text, nullable=True)
    allergies = Column(Text, nullable=True)

    status = Column(String, default="active")  # active / discharged
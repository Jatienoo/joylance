from pydantic import BaseModel
from datetime import datetime

# -------- INVOICE --------
class InvoiceCreate(BaseModel):
    resident_id: int
    amount: float
    due_date: datetime

class InvoiceOut(InvoiceCreate):
    id: int
    status: str

    class Config:
        from_attributes = True


# -------- PAYMENT --------
class PaymentCreate(BaseModel):
    invoice_id: int
    amount: float
    method: str

class PaymentOut(PaymentCreate):
    id: int

    class Config:
        from_attributes = True
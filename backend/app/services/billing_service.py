from sqlalchemy.orm import Session
from app.models.invoice import Invoice
from app.models.payment import Payment


# -------- INVOICE --------
def create_invoice(db: Session, data):
    invoice = Invoice(**data.dict())
    db.add(invoice)
    db.commit()
    db.refresh(invoice)
    return invoice


def get_invoices(db: Session):
    return db.query(Invoice).all()


def get_invoices_by_resident(db: Session, resident_id: int):
    return db.query(Invoice).filter(Invoice.resident_id == resident_id).all()


# -------- PAYMENT --------
def create_payment(db: Session, data):
    payment = Payment(**data.dict())
    db.add(payment)

    # mark invoice as paid
    invoice = db.query(Invoice).filter(Invoice.id == data.invoice_id).first()
    if invoice:
        invoice.status = "paid"

    db.commit()
    db.refresh(payment)
    return payment
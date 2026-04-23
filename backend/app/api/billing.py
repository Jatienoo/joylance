from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.core.roles import require_roles
from app.models.user import User

from app.schemas.billing import (
    InvoiceCreate, InvoiceOut,
    PaymentCreate, PaymentOut
)

from app.services.billing_service import (
    create_invoice,
    get_invoices,
    get_invoices_by_resident,
    create_payment
)

router = APIRouter(prefix="/billing", tags=["Billing"])


# -------- INVOICES --------
@router.post("/invoices", response_model=InvoiceOut)
def add_invoice(
    data: InvoiceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin", "billing_admin"]))
):
    return create_invoice(db, data)


@router.get("/invoices", response_model=list[InvoiceOut])
def list_invoices(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin", "billing_admin"]))
):
    return get_invoices(db)


@router.get("/invoices/{resident_id}", response_model=list[InvoiceOut])
def resident_invoices(
    resident_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin", "billing_admin", "family"]))
):
    return get_invoices_by_resident(db, resident_id)


# -------- PAYMENTS --------
@router.post("/payments", response_model=PaymentOut)
def pay_invoice(
    data: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin", "billing_admin", "family"]))
):
    return create_payment(db, data)
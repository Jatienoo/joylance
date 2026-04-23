from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.schemas.user import UserCreate, UserOut
from app.services.user_service import create_user
from fastapi.security import OAuth2PasswordRequestForm
from app.services.user_service import get_user_by_email
from app.core.security import verify_password
from app.core.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

ALLOWED_PUBLIC_ROLES = ["family", "resident"]

@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    if user.role not in ALLOWED_PUBLIC_ROLES:
        raise HTTPException(status_code=403, detail="Role not allowed")

    return create_user(db, user)

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = get_user_by_email(db, form_data.username)

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
    "sub": user.email,
    "role": user.role,
    "user_id": user.id
})

    return {
        "access_token": token,
        "token_type": "bearer"
    }
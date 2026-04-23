from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.roles import require_roles
from app.db.deps import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.schemas.admin import UpdateRole
from app.services.user_service import (
    get_all_users,
    create_admin_user,
    update_user_role,
    deactivate_user,
    get_user_by_id
)

router = APIRouter(prefix="/admin", tags=["Admin"])


# ✅ Create user (admin only)
@router.post("/users", response_model=UserOut)
def create_user_admin(
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin"]))
):
    return create_admin_user(db, user)


# ✅ Get all users
@router.get("/users", response_model=list[UserOut])
def list_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin"]))
):
    return get_all_users(db)


# ✅ Update role
@router.put("/users/{user_id}/role", response_model=UserOut)
def change_role(
    user_id: int,
    data: UpdateRole,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin"]))
):
    user = update_user_role(db, user_id, data.role)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


# ✅ Deactivate user
@router.put("/users/{user_id}/deactivate")
def deactivate(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["super_admin"]))
):
    user = deactivate_user(db, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User deactivated"}
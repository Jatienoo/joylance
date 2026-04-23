from fastapi import Depends, HTTPException
from app.core.deps import get_current_user
from app.models.user import User

def require_roles(allowed_roles: list[str]):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="Not enough permissions"
            )
        return current_user

    return role_checker
from pydantic import BaseModel
from typing import Literal

class UpdateRole(BaseModel):
    role: Literal[
        "super_admin",
        "facility_manager",
        "doctor",
        "nurse",
        "support_staff",
        "family",
        "resident",
        "billing_admin"
    ]
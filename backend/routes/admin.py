from fastapi import APIRouter, Depends

from backend.auth.dependencies import require_role
from backend.models.user import User


router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
)


@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(
        require_role("admin")
    ),
):
    return {
        "message": "Welcome to the admin dashboard",
        "user_id": current_user.id,
    }
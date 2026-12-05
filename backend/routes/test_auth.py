from fastapi import APIRouter, Depends

from backend.auth.dependencies import get_current_user
from backend.models.user import User


router = APIRouter(
    prefix="/test-auth",
    tags=["Authentication Test"],
)


@router.get("/me")
def get_current_user_info(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
    }
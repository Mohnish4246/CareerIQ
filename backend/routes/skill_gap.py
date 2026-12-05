from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db

from backend.schemas.skill_gap import (
    SkillGapResponse
)

from backend.services.skill_gap_service import (
    calculate_skill_gap
)


router = APIRouter(
    prefix="/skills",
    tags=["Skill Gap"]
)


@router.get(
    "/gap/{career_id}",
    response_model=SkillGapResponse
)
def skill_gap(
    career_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    result = calculate_skill_gap(
        db,
        student.id,
        career_id
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Career role not found"
        )

    return result
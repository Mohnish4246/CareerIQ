from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db

from backend.schemas.career import (
    CareerResponse,
    CareerDetailResponse,
    CareerSkillResponse
)

from backend.services.career_service import (
    get_all_careers,
    get_career_with_skills
)


router = APIRouter(
    prefix="/careers",
    tags=["Career Roles"]
)


@router.get(
    "",
    response_model=list[CareerResponse]
)
def list_careers(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_all_careers(db)


@router.get(
    "/{career_id}",
    response_model=CareerDetailResponse
)
def career_details(
    career_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    career = get_career_with_skills(
        db,
        career_id
    )

    if career is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Career role not found"
        )

    return CareerDetailResponse(
        id=career.id,
        name=career.name,
        description=career.description,
        industry=career.industry,
        education_level=career.education_level,
        demand_level=career.demand_level,
        skills=[
            CareerSkillResponse(
                skill_id=item.skill_id,
                skill_name=item.skill.name,
                required_level=item.required_level,
                importance=item.importance
            )
            for item in career.skills
        ]
    )
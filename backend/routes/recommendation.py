from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db
from backend.schemas.recommendation import CareerRecommendationResponse
from backend.services.recommendation_service import (
    get_career_recommendations,
)


router = APIRouter(
    prefix="/career",
    tags=["Career Recommendations"],
)


@router.get(
    "/recommendations",
    response_model=CareerRecommendationResponse,
)
def career_recommendations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    if current_user.student is None:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found",
        )

    recommendations = get_career_recommendations(
        db=db,
        student_id=current_user.student.id,
    )

    return {
        "recommendations": recommendations
    }
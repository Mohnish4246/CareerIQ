from fastapi import APIRouter, Depends, HTTPException

from backend.schemas.career_prediction import (
    CareerPredictionRequest,
    CareerPredictionResponse,
)
from backend.auth.dependencies import get_current_user
from ml.prediction.prediction_service import career_prediction_service


router = APIRouter(
    prefix="/career",
    tags=["Career Prediction"],
)


@router.post(
    "/predict",
    response_model=CareerPredictionResponse,
)
def predict_career(
    request: CareerPredictionRequest,
    current_user=Depends(get_current_user),
):
    try:
        student_data = request.model_dump()

        result = career_prediction_service.predict_with_explanation(
            student_data
        )

        return result

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )

    except Exception:
        # Log the full exception server-side in production.
        raise HTTPException(
            status_code=500,
            detail="Career prediction failed.",
        )
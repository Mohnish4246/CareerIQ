from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db

from backend.schemas.assessment import (
    AssessmentCategoryResponse,
    AssessmentQuestionResponse,
    AssessmentSubmitRequest,
    AssessmentResultResponse
)

from backend.services.assessment_service import (
    get_categories,
    get_questions_by_category,
    submit_assessment,
    get_result_history,
    get_assessment_analytics
)


router = APIRouter(
    prefix="/assessment",
    tags=["Assessment"]
)


@router.get(
    "/categories",
    response_model=list[AssessmentCategoryResponse]
)
def list_categories(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_categories(db)


@router.get(
    "/questions/{category_id}",
    response_model=list[AssessmentQuestionResponse]
)
def list_questions(
    category_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    questions = get_questions_by_category(
        db,
        category_id
    )

    if not questions:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No questions found for this category"
        )

    return questions


@router.post(
    "/submit",
    response_model=AssessmentResultResponse
)
def submit(
    data: AssessmentSubmitRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    result = submit_assessment(
        db=db,
        student_id=student.id,
        category_id=data.category_id,
        answers=data.answers
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assessment category has no questions"
        )

    return AssessmentResultResponse(
        id=result.id,
        category_id=result.category_id,
        total_questions=result.total_questions,
        attempted=result.attempted,
        correct=result.correct,
        score=result.score,
        percentage=result.percentage,
        accuracy=result.accuracy,
        created_at=result.created_at.isoformat()
    )


@router.get(
    "/history",
    response_model=list[AssessmentResultResponse]
)
def history(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    results = get_result_history(
        db,
        student.id
    )

    return [
        AssessmentResultResponse(
            id=result.id,
            category_id=result.category_id,
            total_questions=result.total_questions,
            attempted=result.attempted,
            correct=result.correct,
            score=result.score,
            percentage=result.percentage,
            accuracy=result.accuracy,
            created_at=result.created_at.isoformat()
        )
        for result in results
    ]

@router.get(
    "/analytics"
)
def analytics(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    return get_assessment_analytics(
        db,
        student.id
    )
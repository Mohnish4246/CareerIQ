from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db
from backend.models.student import Student
from backend.models.user import User
from backend.schemas.student import (
    StudentProfileResponse,
    StudentProfileUpdate,
)
from backend.services.student_service import (
    create_student_profile,
    get_student_profile,
    update_student_profile,
)


router = APIRouter(
    prefix="/student",
    tags=["Student"],
)


@router.get(
    "/me",
)
def get_current_student_user(
    current_user: User = Depends(get_current_user),
):
    return {
        "user_id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
    }


@router.get(
    "/profile",
    response_model=StudentProfileResponse,
)
def get_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    student = get_student_profile(
        db=db,
        user_id=current_user.id,
    )

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found",
        )

    return student


@router.put(
    "/profile",
    response_model=StudentProfileResponse,
)
def save_profile(
    data: StudentProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    student = get_student_profile(
        db=db,
        user_id=current_user.id,
    )

    if student is None:
        student = create_student_profile(
            db=db,
            user_id=current_user.id,
            data=data,
        )
    else:
        student = update_student_profile(
            db=db,
            student=student,
            data=data,
        )

    return student
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db

from backend.schemas.academic import (
    AcademicRecordCreate,
    AcademicRecordUpdate,
    AcademicRecordResponse
)

from backend.services.academic_service import (
    get_academic_records,
    get_academic_record,
    create_academic_record,
    update_academic_record,
    delete_academic_record
)


router = APIRouter(
    prefix="/student/academic",
    tags=["Academic Records"]
)


@router.get(
    "",
    response_model=list[AcademicRecordResponse]
)
def list_academic_records(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    return get_academic_records(
        db,
        student.id
    )


@router.post(
    "",
    response_model=AcademicRecordResponse,
    status_code=status.HTTP_201_CREATED
)
def add_academic_record(
    data: AcademicRecordCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    existing = get_academic_record(
        db,
        student.id,
        data.semester
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Academic record already exists for this semester"
        )

    return create_academic_record(
        db,
        student.id,
        data
    )


@router.put(
    "/{semester}",
    response_model=AcademicRecordResponse
)
def update_academic_record_route(
    semester: int,
    data: AcademicRecordUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    record = get_academic_record(
        db,
        student.id,
        semester
    )

    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic record not found"
        )

    return update_academic_record(
        db,
        record,
        data
    )


@router.delete(
    "/{semester}"
)
def delete_academic_record_route(
    semester: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    record = get_academic_record(
        db,
        student.id,
        semester
    )

    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic record not found"
        )

    delete_academic_record(
        db,
        record
    )

    return {
        "message": "Academic record deleted successfully"
    }
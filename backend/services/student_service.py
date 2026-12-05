from sqlalchemy.orm import Session

from backend.models.student import Student
from backend.schemas.student import StudentProfileUpdate


def get_student_profile(
    db: Session,
    user_id: int,
) -> Student | None:

    return (
        db.query(Student)
        .filter(Student.user_id == user_id)
        .first()
    )


def create_student_profile(
    db: Session,
    user_id: int,
    data: StudentProfileUpdate,
) -> Student:

    student = Student(
        user_id=user_id,
        **data.model_dump(),
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def update_student_profile(
    db: Session,
    student: Student,
    data: StudentProfileUpdate,
) -> Student:

    update_data = data.model_dump()

    for field, value in update_data.items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)

    return student
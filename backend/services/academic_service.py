from sqlalchemy.orm import Session

from backend.models.academic_record import AcademicRecord


def get_academic_records(
    db: Session,
    student_id: int
):
    return (
        db.query(AcademicRecord)
        .filter(
            AcademicRecord.student_id == student_id
        )
        .order_by(AcademicRecord.semester)
        .all()
    )


def get_academic_record(
    db: Session,
    student_id: int,
    semester: int
):
    return (
        db.query(AcademicRecord)
        .filter(
            AcademicRecord.student_id == student_id,
            AcademicRecord.semester == semester
        )
        .first()
    )


def create_academic_record(
    db: Session,
    student_id: int,
    data
):
    record = AcademicRecord(
        student_id=student_id,
        **data.model_dump()
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


def update_academic_record(
    db: Session,
    record: AcademicRecord,
    data
):
    for field, value in data.model_dump().items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)

    return record


def delete_academic_record(
    db: Session,
    record: AcademicRecord
):
    db.delete(record)
    db.commit()
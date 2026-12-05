from sqlalchemy.orm import Session

from backend.models.career_role import CareerRole


def get_all_careers(db: Session):
    return (
        db.query(CareerRole)
        .order_by(CareerRole.name)
        .all()
    )


def get_career(
    db: Session,
    career_id: int
):
    return (
        db.query(CareerRole)
        .filter(
            CareerRole.id == career_id
        )
        .first()
    )


def get_career_with_skills(
    db: Session,
    career_id: int
):
    return (
        db.query(CareerRole)
        .filter(
            CareerRole.id == career_id
        )
        .first()
    )
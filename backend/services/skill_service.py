from sqlalchemy.orm import Session

from backend.models.skill import Skill
from backend.models.student_skill import StudentSkill


def get_all_skills(db: Session):
    return (
        db.query(Skill)
        .order_by(Skill.category, Skill.name)
        .all()
    )


def get_student_skills(db: Session, student_id: int):
    return (
        db.query(StudentSkill)
        .filter(StudentSkill.student_id == student_id)
        .all()
    )


def get_skill_by_id(db: Session, skill_id: int):
    return (
        db.query(Skill)
        .filter(Skill.id == skill_id)
        .first()
    )


def get_student_skill(
    db: Session,
    student_id: int,
    skill_id: int
):
    return (
        db.query(StudentSkill)
        .filter(
            StudentSkill.student_id == student_id,
            StudentSkill.skill_id == skill_id
        )
        .first()
    )


def get_level_label(level: int) -> str:

    if level < 40:
        return "Beginner"

    if level < 70:
        return "Intermediate"

    if level < 85:
        return "Advanced"

    return "Expert"


def add_student_skill(
    db: Session,
    student_id: int,
    skill_id: int,
    level: int
):
    student_skill = StudentSkill(
        student_id=student_id,
        skill_id=skill_id,
        level=level
    )

    db.add(student_skill)
    db.commit()
    db.refresh(student_skill)

    return student_skill


def update_student_skill(
    db: Session,
    student_skill: StudentSkill,
    level: int
):
    student_skill.level = level

    db.commit()
    db.refresh(student_skill)

    return student_skill


def delete_student_skill(
    db: Session,
    student_skill: StudentSkill
):
    db.delete(student_skill)
    db.commit()
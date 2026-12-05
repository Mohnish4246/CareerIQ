from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class StudentSkill(Base):
    __tablename__ = "student_skills"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    skill_id = Column(
        Integer,
        ForeignKey("skills.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    level = Column(
        Integer,
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "skill_id",
            name="uq_student_skill"
        ),
        CheckConstraint(
            "level >= 1 AND level <= 100",
            name="check_skill_level"
        ),
    )

    student = relationship(
        "Student",
        back_populates="skills"
    )

    skill = relationship(
        "Skill",
        back_populates="student_skills"
    )
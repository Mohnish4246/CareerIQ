from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class CareerSkill(Base):
    __tablename__ = "career_skills"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    career_id = Column(
        Integer,
        ForeignKey(
            "career_roles.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    skill_id = Column(
        Integer,
        ForeignKey(
            "skills.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    required_level = Column(
        Integer,
        nullable=False
    )

    importance = Column(
        Integer,
        nullable=False,
        default=1
    )

    __table_args__ = (
        UniqueConstraint(
            "career_id",
            "skill_id",
            name="uq_career_skill"
        ),

        CheckConstraint(
            "required_level >= 1 AND required_level <= 100",
            name="check_required_skill_level"
        ),

        CheckConstraint(
            "importance >= 1 AND importance <= 5",
            name="check_skill_importance"
        ),
    )

    career = relationship(
        "CareerRole",
        back_populates="skills"
    )

    skill = relationship(
        "Skill"
    )
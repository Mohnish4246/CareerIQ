from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    Float,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class AssessmentResult(Base):
    __tablename__ = "assessment_results"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        ForeignKey(
            "students.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    category_id = Column(
        Integer,
        ForeignKey(
            "assessment_categories.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    total_questions = Column(
        Integer,
        nullable=False
    )

    attempted = Column(
        Integer,
        nullable=False
    )

    correct = Column(
        Integer,
        nullable=False
    )

    score = Column(
        Float,
        nullable=False
    )

    percentage = Column(
        Float,
        nullable=False
    )

    accuracy = Column(
        Float,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    student = relationship(
        "Student",
        back_populates="assessment_results"
    )

    category = relationship(
        "AssessmentCategory",
        back_populates="results"
    )

    answers = relationship(
        "AssessmentAnswer",
        back_populates="result",
        cascade="all, delete-orphan"
    )
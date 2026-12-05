from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    CheckConstraint
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class AssessmentQuestion(Base):
    __tablename__ = "assessment_questions"

    id = Column(
        Integer,
        primary_key=True,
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

    question = Column(
        Text,
        nullable=False
    )

    option_a = Column(
        String(500),
        nullable=False
    )

    option_b = Column(
        String(500),
        nullable=False
    )

    option_c = Column(
        String(500),
        nullable=False
    )

    option_d = Column(
        String(500),
        nullable=False
    )

    correct_option = Column(
        String(1),
        nullable=False
    )

    difficulty = Column(
        String(30),
        nullable=False
    )

    marks = Column(
        Integer,
        nullable=False,
        default=1
    )

    __table_args__ = (
        CheckConstraint(
            "correct_option IN ('A', 'B', 'C', 'D')",
            name="check_correct_option"
        ),

        CheckConstraint(
            "difficulty IN ('easy', 'medium', 'hard')",
            name="check_difficulty"
        ),

        CheckConstraint(
            "marks > 0",
            name="check_marks"
        ),
    )

    category = relationship(
        "AssessmentCategory",
        back_populates="questions"
    )
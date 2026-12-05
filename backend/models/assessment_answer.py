from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class AssessmentAnswer(Base):
    __tablename__ = "assessment_answers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    result_id = Column(
        Integer,
        ForeignKey(
            "assessment_results.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    question_id = Column(
        Integer,
        ForeignKey(
            "assessment_questions.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    selected_option = Column(
        String(1),
        nullable=True
    )

    correct_option = Column(
        String(1),
        nullable=False
    )

    is_correct = Column(
        Boolean,
        nullable=False
    )

    difficulty = Column(
        String(30),
        nullable=False
    )

    marks_obtained = Column(
        Integer,
        nullable=False,
        default=0
    )

    result = relationship(
        "AssessmentResult",
        back_populates="answers"
    )

    question = relationship(
        "AssessmentQuestion"
    )
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class AssessmentCategory(Base):
    __tablename__ = "assessment_categories"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    description = Column(
        Text,
        nullable=True
    )

    questions = relationship(
        "AssessmentQuestion",
        back_populates="category",
        cascade="all, delete-orphan"
    )

    results = relationship(
        "AssessmentResult",
        back_populates="category",
        cascade="all, delete-orphan"
    )

from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.database import Base


class RoadmapProgress(Base):
    __tablename__ = "roadmap_progress"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "career_name",
            "milestone_key",
            name="uq_student_career_milestone",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    career_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    milestone_key: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

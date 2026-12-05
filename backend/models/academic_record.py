from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class AcademicRecord(Base):
    __tablename__ = "academic_records"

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

    semester = Column(
        Integer,
        nullable=False
    )

    cgpa = Column(
        Float,
        nullable=False
    )

    percentage = Column(
        Float,
        nullable=True
    )

    grade = Column(
        String(10),
        nullable=True
    )

    academic_year = Column(
        String(20),
        nullable=True
    )

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "semester",
            name="uq_student_semester"
        ),

        CheckConstraint(
            "semester >= 1 AND semester <= 20",
            name="check_semester"
        ),

        CheckConstraint(
            "cgpa >= 0 AND cgpa <= 10",
            name="check_cgpa"
        ),

        CheckConstraint(
            "percentage >= 0 AND percentage <= 100",
            name="check_percentage"
        ),
    )

    student = relationship(
        "Student",
        back_populates="academic_records"
    )
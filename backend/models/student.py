from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.database import Base


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    age: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    education: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    college: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
    )

    degree: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    semester: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    cgpa: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    communication_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    aptitude_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    problem_solving_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    career_interest: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
    )

    preferred_career: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    user = relationship(
        "User",
        back_populates="student",
    )

    skills = relationship(
        "StudentSkill",
        back_populates="student",
        cascade="all, delete-orphan"
    )

    academic_records = relationship(
        "AcademicRecord",
        back_populates="student",
        cascade="all, delete-orphan"
    )
    projects = relationship(
        "Project",
        back_populates="student",
        cascade="all, delete-orphan"
    )

    certifications = relationship(
        "Certification",
        back_populates="student",
        cascade="all, delete-orphan"
    )

    internships = relationship(
        "Internship",
        back_populates="student",
        cascade="all, delete-orphan"
    )

    assessment_results = relationship(
        "AssessmentResult",
        back_populates="student",
        cascade="all, delete-orphan"
    )
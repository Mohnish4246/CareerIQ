from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class Internship(Base):
    __tablename__ = "internships"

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

    company_name = Column(
        String(150),
        nullable=False
    )

    role = Column(
        String(150),
        nullable=True
    )

    description = Column(
        Text,
        nullable=True
    )

    start_date = Column(
        String(30),
        nullable=True
    )

    end_date = Column(
        String(30),
        nullable=True
    )

    technologies = Column(
        String(300),
        nullable=True
    )

    student = relationship(
        "Student",
        back_populates="internships"
    )
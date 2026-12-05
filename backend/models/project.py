from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class Project(Base):
    __tablename__ = "projects"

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

    title = Column(
        String(150),
        nullable=False
    )

    description = Column(
        Text,
        nullable=True
    )

    technology = Column(
        String(300),
        nullable=True
    )

    project_type = Column(
        String(100),
        nullable=True
    )

    github_url = Column(
        String(300),
        nullable=True
    )

    live_url = Column(
        String(300),
        nullable=True
    )

    student = relationship(
        "Student",
        back_populates="projects"
    )
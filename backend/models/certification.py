from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class Certification(Base):
    __tablename__ = "certifications"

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

    name = Column(
        String(200),
        nullable=False
    )

    issuing_organization = Column(
        String(150),
        nullable=True
    )

    issue_date = Column(
        String(30),
        nullable=True
    )

    credential_id = Column(
        String(150),
        nullable=True
    )

    credential_url = Column(
        String(300),
        nullable=True
    )

    student = relationship(
        "Student",
        back_populates="certifications"
    )
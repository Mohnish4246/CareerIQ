from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from backend.database.database import Base


class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    category = Column(
        String(100),
        nullable=False,
        index=True
    )

    description = Column(
        Text,
        nullable=True
    )

    student_skills = relationship(
        "StudentSkill",
        back_populates="skill",
        cascade="all, delete-orphan"
    )
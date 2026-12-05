from sqlalchemy import (
    Column,
    Integer,
    String,
    Text
)
from sqlalchemy.orm import relationship

from backend.database.database import Base


class CareerRole(Base):
    __tablename__ = "career_roles"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True
    )

    description = Column(
        Text,
        nullable=True
    )

    industry = Column(
        String(100),
        nullable=True
    )

    education_level = Column(
        String(100),
        nullable=True
    )

    demand_level = Column(
        String(50),
        nullable=True
    )

    skills = relationship(
        "CareerSkill",
        back_populates="career",
        cascade="all, delete-orphan"
    )

from pydantic import BaseModel, Field


class CareerPredictionRequest(BaseModel):
    cgpa: float = Field(ge=0, le=10)

    python: float = Field(ge=0, le=100)
    sql: float = Field(ge=0, le=100)
    statistics: float = Field(ge=0, le=100)
    machine_learning: float = Field(ge=0, le=100)
    communication: float = Field(ge=0, le=100)
    aptitude: float = Field(ge=0, le=100)
    problem_solving: float = Field(ge=0, le=100)

    projects: int = Field(ge=0)
    certifications: int = Field(ge=0)
    internship: int = Field(ge=0)


class CareerFactor(BaseModel):
    feature: str
    contribution: float
    direction: str
    feature_value: float


class CareerExplanation(BaseModel):
    method: str
    top_factors: list[CareerFactor]
    strengths: list[str]
    improvement_suggestions: list[str]


class CareerPredictionResponse(BaseModel):
    predicted_career: str
    explanation: CareerExplanation

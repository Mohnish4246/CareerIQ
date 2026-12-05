from pydantic import BaseModel, Field


class CareerRecommendation(BaseModel):
    career_id: int
    career_name: str

    skill_match: float = Field(ge=0, le=100)
    assessment_match: float = Field(ge=0, le=100)
    academic_match: float = Field(ge=0, le=100)
    interest_match: float = Field(ge=0, le=100)
    experience_match: float = Field(ge=0, le=100)

    final_score: float = Field(ge=0, le=100)

    recommendation_reason: str


class CareerRecommendationResponse(BaseModel):
    recommendations: list[CareerRecommendation]
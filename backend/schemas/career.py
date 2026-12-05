from pydantic import BaseModel


class CareerSkillResponse(BaseModel):
    skill_id: int
    skill_name: str
    required_level: int
    importance: int


class CareerResponse(BaseModel):
    id: int
    name: str
    description: str | None
    industry: str | None
    education_level: str | None
    demand_level: str | None

    model_config = {
        "from_attributes": True
    }


class CareerDetailResponse(BaseModel):
    id: int
    name: str
    description: str | None
    industry: str | None
    education_level: str | None
    demand_level: str | None
    skills: list[CareerSkillResponse]
from pydantic import BaseModel, Field


class SkillResponse(BaseModel):
    id: int
    name: str
    category: str
    description: str | None = None

    model_config = {
        "from_attributes": True
    }


class StudentSkillCreate(BaseModel):
    skill_id: int = Field(gt=0)
    level: int = Field(ge=1, le=100)


class StudentSkillUpdate(BaseModel):
    level: int = Field(ge=1, le=100)


class StudentSkillResponse(BaseModel):
    skill_id: int
    name: str
    category: str
    level: int
    level_label: str
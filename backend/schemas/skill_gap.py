from pydantic import BaseModel


class SkillGapItem(BaseModel):
    skill_id: int
    skill_name: str

    student_level: int
    required_level: int

    gap: int
    gap_percentage: float

    status: str
    priority: str
    importance: int


class SkillGapResponse(BaseModel):
    career_id: int
    career_name: str

    total_required_skills: int
    strong_skills: int
    moderate_skills: int
    weak_skills: int
    missing_skills: int

    overall_match_percentage: float

    skills: list[SkillGapItem]
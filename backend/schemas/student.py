from pydantic import BaseModel, Field


class StudentProfileUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)

    age: int | None = Field(
        default=None,
        ge=16,
        le=100,
    )

    education: str | None = Field(
        default=None,
        max_length=100,
    )

    college: str | None = Field(
        default=None,
        max_length=200,
    )

    degree: str | None = Field(
        default=None,
        max_length=100,
    )

    semester: int | None = Field(
        default=None,
        ge=1,
        le=20,
    )

    cgpa: float | None = Field(
        default=None,
        ge=0,
        le=10,
    )

    communication_score: float | None = Field(
        default=None,
        ge=0,
        le=100,
    )

    aptitude_score: float | None = Field(
        default=None,
        ge=0,
        le=100,
    )

    problem_solving_score: float | None = Field(
        default=None,
        ge=0,
        le=100,
    )

    career_interest: str | None = Field(
        default=None,
        max_length=200,
    )

    preferred_career: str | None = Field(
        default=None,
        max_length=100,
    )


class StudentProfileResponse(BaseModel):
    id: int
    user_id: int
    name: str
    age: int | None
    education: str | None
    college: str | None
    degree: str | None
    semester: int | None
    cgpa: float | None
    communication_score: float | None
    aptitude_score: float | None
    problem_solving_score: float | None
    career_interest: str | None
    preferred_career: str | None

    model_config = {
        "from_attributes": True
    }
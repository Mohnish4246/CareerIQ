from pydantic import BaseModel, Field


class AcademicRecordCreate(BaseModel):
    semester: int = Field(
        ge=1,
        le=20
    )

    cgpa: float = Field(
        ge=0,
        le=10
    )

    percentage: float | None = Field(
        default=None,
        ge=0,
        le=100
    )

    grade: str | None = Field(
        default=None,
        max_length=10
    )

    academic_year: str | None = Field(
        default=None,
        max_length=20
    )


class AcademicRecordUpdate(BaseModel):
    cgpa: float = Field(
        ge=0,
        le=10
    )

    percentage: float | None = Field(
        default=None,
        ge=0,
        le=100
    )

    grade: str | None = Field(
        default=None,
        max_length=10
    )

    academic_year: str | None = Field(
        default=None,
        max_length=20
    )


class AcademicRecordResponse(BaseModel):
    id: int
    semester: int
    cgpa: float
    percentage: float | None
    grade: str | None
    academic_year: str | None

    model_config = {
        "from_attributes": True
    }
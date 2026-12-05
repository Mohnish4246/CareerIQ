from pydantic import BaseModel, Field


# -------------------------
# Project
# -------------------------

class ProjectCreate(BaseModel):
    title: str = Field(
        min_length=2,
        max_length=150
    )

    description: str | None = Field(
        default=None,
        max_length=2000
    )

    technology: str | None = Field(
        default=None,
        max_length=300
    )

    project_type: str | None = Field(
        default=None,
        max_length=100
    )

    github_url: str | None = Field(
        default=None,
        max_length=300
    )

    live_url: str | None = Field(
        default=None,
        max_length=300
    )


class ProjectResponse(ProjectCreate):
    id: int

    model_config = {
        "from_attributes": True
    }


# -------------------------
# Certification
# -------------------------

class CertificationCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=200
    )

    issuing_organization: str | None = Field(
        default=None,
        max_length=150
    )

    issue_date: str | None = Field(
        default=None,
        max_length=30
    )

    credential_id: str | None = Field(
        default=None,
        max_length=150
    )

    credential_url: str | None = Field(
        default=None,
        max_length=300
    )


class CertificationResponse(CertificationCreate):
    id: int

    model_config = {
        "from_attributes": True
    }


# -------------------------
# Internship
# -------------------------

class InternshipCreate(BaseModel):
    company_name: str = Field(
        min_length=2,
        max_length=150
    )

    role: str | None = Field(
        default=None,
        max_length=150
    )

    description: str | None = Field(
        default=None,
        max_length=2000
    )

    start_date: str | None = Field(
        default=None,
        max_length=30
    )

    end_date: str | None = Field(
        default=None,
        max_length=30
    )

    technologies: str | None = Field(
        default=None,
        max_length=300
    )


class InternshipResponse(InternshipCreate):
    id: int

    model_config = {
        "from_attributes": True
    }
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db

from backend.schemas.experience import (
    ProjectCreate,
    ProjectResponse,
    CertificationCreate,
    CertificationResponse,
    InternshipCreate,
    InternshipResponse
)

from backend.services.experience_service import (
    get_projects,
    create_project,
    get_project,
    delete_project,
    get_certifications,
    create_certification,
    get_certification,
    delete_certification,
    get_internships,
    create_internship,
    get_internship,
    delete_internship
)


router = APIRouter(
    prefix="/student",
    tags=["Student Experience"]
)


def get_student_or_404(current_user):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    return student


# ==================================================
# PROJECTS
# ==================================================

@router.get(
    "/projects",
    response_model=list[ProjectResponse]
)
def list_projects(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    return get_projects(
        db,
        student.id
    )


@router.post(
    "/projects",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
def add_project(
    data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    return create_project(
        db,
        student.id,
        data
    )


@router.delete(
    "/projects/{project_id}"
)
def remove_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    project = get_project(
        db,
        student.id,
        project_id
    )

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    delete_project(
        db,
        project
    )

    return {
        "message": "Project deleted successfully"
    }


# ==================================================
# CERTIFICATIONS
# ==================================================

@router.get(
    "/certifications",
    response_model=list[CertificationResponse]
)
def list_certifications(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    return get_certifications(
        db,
        student.id
    )


@router.post(
    "/certifications",
    response_model=CertificationResponse,
    status_code=status.HTTP_201_CREATED
)
def add_certification(
    data: CertificationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    return create_certification(
        db,
        student.id,
        data
    )


@router.delete(
    "/certifications/{certification_id}"
)
def remove_certification(
    certification_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    certification = get_certification(
        db,
        student.id,
        certification_id
    )

    if certification is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certification not found"
        )

    delete_certification(
        db,
        certification
    )

    return {
        "message": "Certification deleted successfully"
    }


# ==================================================
# INTERNSHIPS
# ==================================================

@router.get(
    "/internships",
    response_model=list[InternshipResponse]
)
def list_internships(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    return get_internships(
        db,
        student.id
    )


@router.post(
    "/internships",
    response_model=InternshipResponse,
    status_code=status.HTTP_201_CREATED
)
def add_internship(
    data: InternshipCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    return create_internship(
        db,
        student.id,
        data
    )


@router.delete(
    "/internships/{internship_id}"
)
def remove_internship(
    internship_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = get_student_or_404(current_user)

    internship = get_internship(
        db,
        student.id,
        internship_id
    )

    if internship is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Internship not found"
        )

    delete_internship(
        db,
        internship
    )

    return {
        "message": "Internship deleted successfully"
    }
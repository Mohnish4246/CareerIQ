from sqlalchemy.orm import Session

from backend.models.project import Project
from backend.models.certification import Certification
from backend.models.internship import Internship


# -------------------------
# Projects
# -------------------------

def get_projects(
    db: Session,
    student_id: int
):
    return (
        db.query(Project)
        .filter(Project.student_id == student_id)
        .order_by(Project.id.desc())
        .all()
    )


def create_project(
    db: Session,
    student_id: int,
    data
):
    project = Project(
        student_id=student_id,
        **data.model_dump()
    )

    db.add(project)
    db.commit()
    db.refresh(project)

    return project


def get_project(
    db: Session,
    student_id: int,
    project_id: int
):
    return (
        db.query(Project)
        .filter(
            Project.id == project_id,
            Project.student_id == student_id
        )
        .first()
    )


def delete_project(
    db: Session,
    project: Project
):
    db.delete(project)
    db.commit()


# -------------------------
# Certifications
# -------------------------

def get_certifications(
    db: Session,
    student_id: int
):
    return (
        db.query(Certification)
        .filter(
            Certification.student_id == student_id
        )
        .order_by(Certification.id.desc())
        .all()
    )


def create_certification(
    db: Session,
    student_id: int,
    data
):
    certification = Certification(
        student_id=student_id,
        **data.model_dump()
    )

    db.add(certification)
    db.commit()
    db.refresh(certification)

    return certification


def get_certification(
    db: Session,
    student_id: int,
    certification_id: int
):
    return (
        db.query(Certification)
        .filter(
            Certification.id == certification_id,
            Certification.student_id == student_id
        )
        .first()
    )


def delete_certification(
    db: Session,
    certification: Certification
):
    db.delete(certification)
    db.commit()


# -------------------------
# Internships
# -------------------------

def get_internships(
    db: Session,
    student_id: int
):
    return (
        db.query(Internship)
        .filter(
            Internship.student_id == student_id
        )
        .order_by(Internship.id.desc())
        .all()
    )


def create_internship(
    db: Session,
    student_id: int,
    data
):
    internship = Internship(
        student_id=student_id,
        **data.model_dump()
    )

    db.add(internship)
    db.commit()
    db.refresh(internship)

    return internship


def get_internship(
    db: Session,
    student_id: int,
    internship_id: int
):
    return (
        db.query(Internship)
        .filter(
            Internship.id == internship_id,
            Internship.student_id == student_id
        )
        .first()
    )


def delete_internship(
    db: Session,
    internship: Internship
):
    db.delete(internship)
    db.commit()
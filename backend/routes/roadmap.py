
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db
from backend.models.student import Student
from backend.models.user import User
from backend.models.roadmap_progress import RoadmapProgress


router = APIRouter(
    prefix="/roadmap",
    tags=["Learning Roadmap"],
)


class RoadmapProgressUpdate(BaseModel):
    career_name: str = Field(min_length=1, max_length=100)
    milestone_key: str = Field(min_length=1, max_length=150)
    completed: bool


def get_authenticated_student(
    db: Session,
    current_user: User,
):
    student = (
        db.query(Student)
        .filter(Student.user_id == current_user.id)
        .first()
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found",
        )

    return student


@router.get("/progress")
def get_roadmap_progress(
    career_name: str = Query(min_length=1, max_length=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    student = get_authenticated_student(db, current_user)

    records = (
        db.query(RoadmapProgress)
        .filter(
            RoadmapProgress.student_id == student.id,
            RoadmapProgress.career_name == career_name,
        )
        .all()
    )

    return {
        "career_name": career_name,
        "progress": {
            record.milestone_key: record.completed
            for record in records
        },
    }


@router.put("/progress")
def update_roadmap_progress(
    data: RoadmapProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    student = get_authenticated_student(db, current_user)

    record = (
        db.query(RoadmapProgress)
        .filter(
            RoadmapProgress.student_id == student.id,
            RoadmapProgress.career_name == data.career_name,
            RoadmapProgress.milestone_key == data.milestone_key,
        )
        .first()
    )

    if record is None:
        record = RoadmapProgress(
            student_id=student.id,
            career_name=data.career_name,
            milestone_key=data.milestone_key,
            completed=data.completed,
        )
        db.add(record)
    else:
        record.completed = data.completed
        record.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(record)

    return {
        "message": "Roadmap progress saved successfully",
        "career_name": record.career_name,
        "milestone_key": record.milestone_key,
        "completed": record.completed,
    }

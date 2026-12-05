from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.auth.dependencies import get_current_user
from backend.database.database import get_db
from backend.schemas.skill import (
    SkillResponse,
    StudentSkillCreate,
    StudentSkillUpdate,
    StudentSkillResponse
)
from backend.services.skill_service import (
    get_all_skills,
    get_skill_by_id,
    get_student_skills,
    get_student_skill,
    add_student_skill,
    update_student_skill,
    delete_student_skill,
    get_level_label
)


router = APIRouter(
    prefix="/skills",
    tags=["Skills"]
)


@router.get(
    "",
    response_model=list[SkillResponse]
)
def list_skills(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_all_skills(db)


@router.get(
    "/student",
    response_model=list[StudentSkillResponse]
)
def list_student_skills(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    student_skills = get_student_skills(
        db,
        student.id
    )

    return [
        StudentSkillResponse(
            skill_id=item.skill_id,
            name=item.skill.name,
            category=item.skill.category,
            level=item.level,
            level_label=get_level_label(item.level)
        )
        for item in student_skills
    ]


@router.post(
    "/student",
    response_model=StudentSkillResponse,
    status_code=status.HTTP_201_CREATED
)
def add_skill(
    data: StudentSkillCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    skill = get_skill_by_id(
        db,
        data.skill_id
    )

    if skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )

    existing = get_student_skill(
        db,
        student.id,
        data.skill_id
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student already has this skill"
        )

    student_skill = add_student_skill(
        db,
        student.id,
        data.skill_id,
        data.level
    )

    return StudentSkillResponse(
        skill_id=skill.id,
        name=skill.name,
        category=skill.category,
        level=student_skill.level,
        level_label=get_level_label(student_skill.level)
    )


@router.put(
    "/student/{skill_id}",
    response_model=StudentSkillResponse
)
def update_skill(
    skill_id: int,
    data: StudentSkillUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    student_skill = get_student_skill(
        db,
        student.id,
        skill_id
    )

    if student_skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student skill not found"
        )

    updated = update_student_skill(
        db,
        student_skill,
        data.level
    )

    return StudentSkillResponse(
        skill_id=updated.skill_id,
        name=updated.skill.name,
        category=updated.skill.category,
        level=updated.level,
        level_label=get_level_label(updated.level)
    )


@router.delete(
    "/student/{skill_id}"
)
def delete_skill(
    skill_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    student = current_user.student

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )

    student_skill = get_student_skill(
        db,
        student.id,
        skill_id
    )

    if student_skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student skill not found"
        )

    delete_student_skill(
        db,
        student_skill
    )

    return {
        "message": "Skill removed successfully"
    }
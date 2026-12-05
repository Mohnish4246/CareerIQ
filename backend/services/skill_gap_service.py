from sqlalchemy.orm import Session

from backend.models.student_skill import StudentSkill
from backend.models.career_role import CareerRole


def classify_skill(
    student_level: int,
    required_level: int
):
    if student_level <= 0:
        return "Missing"

    if student_level >= required_level:
        return "Strong"

    if student_level >= required_level * 0.60:
        return "Moderate"

    return "Weak"


def calculate_priority(
    gap_percentage: float,
    importance: int
):
    priority_score = (
        gap_percentage * importance / 5
    )

    if priority_score >= 50:
        return "High"

    if priority_score >= 20:
        return "Medium"

    return "Low"


def calculate_skill_gap(
    db: Session,
    student_id: int,
    career_id: int
):
    career = (
        db.query(CareerRole)
        .filter(
            CareerRole.id == career_id
        )
        .first()
    )

    if career is None:
        return None

    student_skills = (
        db.query(StudentSkill)
        .filter(
            StudentSkill.student_id == student_id
        )
        .all()
    )

    student_skill_map = {
        item.skill_id: item.level
        for item in student_skills
    }

    results = []

    strong_count = 0
    moderate_count = 0
    weak_count = 0
    missing_count = 0

    weighted_match = 0
    total_importance = 0

    for career_skill in career.skills:

        student_level = student_skill_map.get(
            career_skill.skill_id,
            0
        )

        required_level = (
            career_skill.required_level
        )

        gap = max(
            required_level - student_level,
            0
        )

        gap_percentage = (
            gap / required_level * 100
            if required_level > 0
            else 0
        )

        status = classify_skill(
            student_level,
            required_level
        )

        priority = calculate_priority(
            gap_percentage,
            career_skill.importance
        )

        if status == "Strong":
            strong_count += 1

        elif status == "Moderate":
            moderate_count += 1

        elif status == "Weak":
            weak_count += 1

        else:
            missing_count += 1

        # Skill match is capped at 100%
        skill_match = min(
            student_level / required_level,
            1
        )

        weighted_match += (
            skill_match
            * career_skill.importance
        )

        total_importance += (
            career_skill.importance
        )

        results.append({
            "skill_id": career_skill.skill_id,
            "skill_name": career_skill.skill.name,
            "student_level": student_level,
            "required_level": required_level,
            "gap": gap,
            "gap_percentage": round(
                gap_percentage,
                2
            ),
            "status": status,
            "priority": priority,
            "importance": career_skill.importance
        })

    overall_match_percentage = (
        weighted_match
        / total_importance
        * 100
        if total_importance > 0
        else 0
    )

    return {
        "career_id": career.id,
        "career_name": career.name,
        "total_required_skills": len(
            career.skills
        ),
        "strong_skills": strong_count,
        "moderate_skills": moderate_count,
        "weak_skills": weak_count,
        "missing_skills": missing_count,
        "overall_match_percentage": round(
            overall_match_percentage,
            2
        ),
        "skills": results
    }
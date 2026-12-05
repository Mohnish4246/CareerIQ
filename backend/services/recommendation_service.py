from sqlalchemy.orm import Session

from backend.models.career_role import CareerRole
from backend.models.student import Student
from backend.services.skill_gap_service import calculate_skill_gap


SKILL_WEIGHT = 0.40
ASSESSMENT_WEIGHT = 0.20
ACADEMIC_WEIGHT = 0.15
INTEREST_WEIGHT = 0.10
EXPERIENCE_WEIGHT = 0.15


def calculate_assessment_match(student: Student) -> float:
    results = student.assessment_results

    if not results:
        return 0.0

    percentages = [
        result.percentage
        for result in results
        if result.percentage is not None
    ]

    if not percentages:
        return 0.0

    return sum(percentages) / len(percentages)


def calculate_academic_match(student: Student) -> float:
    records = student.academic_records

    if records:
        cgpas = [
            record.cgpa
            for record in records
            if record.cgpa is not None
        ]

        if cgpas:
            average_cgpa = sum(cgpas) / len(cgpas)

            return min((average_cgpa / 10) * 100, 100)

    if student.cgpa is not None:
        return min((student.cgpa / 10) * 100, 100)

    return 0.0


def calculate_interest_match(
    student: Student,
    career: CareerRole,
) -> float:

    career_name = career.name.lower()

    if (
        student.preferred_career
        and student.preferred_career.lower() == career_name
    ):
        return 100.0

    if (
        student.career_interest
        and career_name in student.career_interest.lower()
    ):
        return 100.0

    return 0.0


def calculate_experience_match(student: Student) -> float:
    score = 0

    if student.projects:
        score += 40

    if student.certifications:
        score += 30

    if student.internships:
        score += 30

    return min(score, 100)


def build_recommendation_reason(
    skill_match: float,
    assessment_match: float,
    academic_match: float,
    interest_match: float,
    experience_match: float,
) -> str:

    factors = []

    if skill_match >= 70:
        factors.append("strong skill alignment")
    elif skill_match >= 40:
        factors.append("moderate skill alignment")

    if assessment_match >= 70:
        factors.append("good assessment performance")

    if academic_match >= 70:
        factors.append("good academic performance")

    if interest_match == 100:
        factors.append("career interest alignment")

    if experience_match >= 70:
        factors.append("relevant experience")

    if not factors:
        return "The current profile has limited matching evidence for this career."

    return "Recommended based on " + ", ".join(factors) + "."


def get_career_recommendations(
    db: Session,
    student_id: int,
):

    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if not student:
        return None

    careers = (
        db.query(CareerRole)
        .order_by(CareerRole.id)
        .all()
    )

    recommendations = []

    for career in careers:

        skill_gap = calculate_skill_gap(
            db=db,
            student_id=student_id,
            career_id=career.id,
        )

        skill_match = skill_gap["overall_match_percentage"]

        assessment_match = calculate_assessment_match(student)

        academic_match = calculate_academic_match(student)

        interest_match = calculate_interest_match(
            student,
            career,
        )

        experience_match = calculate_experience_match(student)

        final_score = (
            skill_match * SKILL_WEIGHT
            + assessment_match * ASSESSMENT_WEIGHT
            + academic_match * ACADEMIC_WEIGHT
            + interest_match * INTEREST_WEIGHT
            + experience_match * EXPERIENCE_WEIGHT
        )

        reason = build_recommendation_reason(
            skill_match=skill_match,
            assessment_match=assessment_match,
            academic_match=academic_match,
            interest_match=interest_match,
            experience_match=experience_match,
        )

        recommendations.append(
            {
                "career_id": career.id,
                "career_name": career.name,
                "skill_match": round(skill_match, 2),
                "assessment_match": round(assessment_match, 2),
                "academic_match": round(academic_match, 2),
                "interest_match": round(interest_match, 2),
                "experience_match": round(experience_match, 2),
                "final_score": round(final_score, 2),
                "recommendation_reason": reason,
            }
        )

    recommendations.sort(
        key=lambda item: item["final_score"],
        reverse=True,
    )

    return recommendations
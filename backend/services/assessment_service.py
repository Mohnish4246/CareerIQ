from sqlalchemy.orm import Session

from backend.models.assessment_category import AssessmentCategory
from backend.models.assessment_question import AssessmentQuestion
from backend.models.assessment_result import AssessmentResult
from backend.models.assessment_answer import AssessmentAnswer


def get_categories(db: Session):
    return (
        db.query(AssessmentCategory)
        .order_by(AssessmentCategory.name)
        .all()
    )


def get_questions_by_category(
    db: Session,
    category_id: int
):
    return (
        db.query(AssessmentQuestion)
        .filter(
            AssessmentQuestion.category_id == category_id
        )
        .order_by(AssessmentQuestion.id)
        .all()
    )


def get_question(
    db: Session,
    question_id: int
):
    return (
        db.query(AssessmentQuestion)
        .filter(
            AssessmentQuestion.id == question_id
        )
        .first()
    )


def get_result_history(
    db: Session,
    student_id: int
):
    return (
        db.query(AssessmentResult)
        .filter(
            AssessmentResult.student_id == student_id
        )
        .order_by(
            AssessmentResult.created_at.desc()
        )
        .all()
    )


def submit_assessment(
    db: Session,
    student_id: int,
    category_id: int,
    answers
):
    questions = get_questions_by_category(
        db,
        category_id
    )

    if not questions:
        return None

    question_map = {
        question.id: question
        for question in questions
    }

    total_questions = len(questions)

    attempted = 0
    correct = 0
    score = 0

    processed_question_ids = set()

    for answer in answers:

        question = question_map.get(
            answer.question_id
        )

        if question is None:
            continue

        # Prevent submitting the same question twice
        if question.id in processed_question_ids:
            continue

        processed_question_ids.add(
            question.id
        )

        selected = answer.selected_option.upper()

        if selected not in {
            "A",
            "B",
            "C",
            "D"
        }:
            continue

        attempted += 1

        is_correct = (
            selected == question.correct_option
        )

        marks_obtained = (
            question.marks
            if is_correct
            else 0
        )

        if is_correct:
            correct += 1
            score += question.marks

    total_marks = sum(
        question.marks
        for question in questions
    )

    percentage = (
        (score / total_marks) * 100
        if total_marks > 0
        else 0
    )

    accuracy = (
        (correct / attempted) * 100
        if attempted > 0
        else 0
    )

    result = AssessmentResult(
        student_id=student_id,
        category_id=category_id,
        total_questions=total_questions,
        attempted=attempted,
        correct=correct,
        score=score,
        percentage=round(percentage, 2),
        accuracy=round(accuracy, 2)
    )

    db.add(result)
    db.flush()

    # Store individual answers
    for question in questions:

        submitted_answer = next(
            (
                answer
                for answer in answers
                if answer.question_id == question.id
            ),
            None
        )

        selected_option = None

        if submitted_answer:
            selected_option = (
                submitted_answer.selected_option.upper()
            )

        is_attempted = selected_option in {
            "A",
            "B",
            "C",
            "D"
        }

        is_correct = (
            is_attempted
            and selected_option
            == question.correct_option
        )

        answer_record = AssessmentAnswer(
            result_id=result.id,
            question_id=question.id,
            selected_option=(
                selected_option
                if is_attempted
                else None
            ),
            correct_option=question.correct_option,
            is_correct=is_correct,
            difficulty=question.difficulty,
            marks_obtained=(
                question.marks
                if is_correct
                else 0
            )
        )

        db.add(answer_record)

    db.commit()
    db.refresh(result)

    return result

def get_assessment_analytics(
    db: Session,
    student_id: int
):
    results = (
        db.query(AssessmentResult)
        .filter(
            AssessmentResult.student_id == student_id
        )
        .all()
    )

    if not results:
        return {
            "total_attempts": 0,
            "average_percentage": 0,
            "average_accuracy": 0,
            "strongest_category": None,
            "weakest_category": None,
            "category_performance": [],
            "difficulty_performance": []
        }

    total_attempts = len(results)

    average_percentage = sum(
        result.percentage
        for result in results
    ) / total_attempts

    average_accuracy = sum(
        result.accuracy
        for result in results
    ) / total_attempts

    # ----------------------------------
    # Category performance
    # ----------------------------------

    category_data = {}

    for result in results:

        category_name = result.category.name

        if category_name not in category_data:
            category_data[category_name] = {
                "attempts": 0,
                "percentage": 0,
                "accuracy": 0
            }

        category_data[category_name]["attempts"] += 1

        category_data[category_name]["percentage"] += (
            result.percentage
        )

        category_data[category_name]["accuracy"] += (
            result.accuracy
        )

    category_performance = []

    for category_name, data in category_data.items():

        attempts = data["attempts"]

        avg_percentage = (
            data["percentage"] / attempts
        )

        avg_accuracy = (
            data["accuracy"] / attempts
        )

        category_performance.append({
            "category": category_name,
            "attempts": attempts,
            "average_percentage": round(
                avg_percentage,
                2
            ),
            "average_accuracy": round(
                avg_accuracy,
                2
            )
        })

    strongest_category = None
    weakest_category = None

    if category_performance:

        strongest = max(
            category_performance,
            key=lambda x: x["average_percentage"]
        )

        weakest = min(
            category_performance,
            key=lambda x: x["average_percentage"]
        )

        strongest_category = strongest["category"]
        weakest_category = weakest["category"]

    # ----------------------------------
    # Difficulty performance
    # ----------------------------------

    answer_records = (
        db.query(AssessmentAnswer)
        .join(
            AssessmentResult,
            AssessmentAnswer.result_id
            == AssessmentResult.id
        )
        .filter(
            AssessmentResult.student_id
            == student_id
        )
        .all()
    )

    difficulty_data = {}

    for answer in answer_records:

        difficulty = answer.difficulty

        if difficulty not in difficulty_data:
            difficulty_data[difficulty] = {
                "total": 0,
                "attempted": 0,
                "correct": 0
            }

        difficulty_data[difficulty]["total"] += 1

        if answer.selected_option is not None:
            difficulty_data[difficulty]["attempted"] += 1

        if answer.is_correct:
            difficulty_data[difficulty]["correct"] += 1

    difficulty_performance = []

    for difficulty, data in difficulty_data.items():

        attempted_count = data["attempted"]

        accuracy = (
            data["correct"]
            / attempted_count
            * 100
            if attempted_count > 0
            else 0
        )

        difficulty_performance.append({
            "difficulty": difficulty,
            "total": data["total"],
            "attempted": attempted_count,
            "correct": data["correct"],
            "accuracy": round(
                accuracy,
                2
            )
        })

    return {
        "total_attempts": total_attempts,
        "average_percentage": round(
            average_percentage,
            2
        ),
        "average_accuracy": round(
            average_accuracy,
            2
        ),
        "strongest_category": strongest_category,
        "weakest_category": weakest_category,
        "category_performance": category_performance,
        "difficulty_performance": difficulty_performance
    }
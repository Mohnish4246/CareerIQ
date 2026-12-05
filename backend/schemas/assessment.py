from pydantic import BaseModel, Field


# ==========================================
# CATEGORY
# ==========================================

class AssessmentCategoryResponse(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = {
        "from_attributes": True
    }


# ==========================================
# QUESTION
# ==========================================

class AssessmentQuestionResponse(BaseModel):
    id: int
    category_id: int
    question: str

    option_a: str
    option_b: str
    option_c: str
    option_d: str

    difficulty: str
    marks: int

    model_config = {
        "from_attributes": True
    }


# ==========================================
# ANSWER
# ==========================================

class AssessmentAnswer(BaseModel):
    question_id: int
    selected_option: str = Field(
        min_length=1,
        max_length=1
    )


# ==========================================
# SUBMISSION
# ==========================================

class AssessmentSubmitRequest(BaseModel):
    category_id: int
    answers: list[AssessmentAnswer]


# ==========================================
# RESULT
# ==========================================

class AssessmentResultResponse(BaseModel):
    id: int
    category_id: int
    total_questions: int
    attempted: int
    correct: int
    score: float
    percentage: float
    accuracy: float
    created_at: str

class DifficultyPerformance(BaseModel):
    difficulty: str
    total: int
    attempted: int
    correct: int
    accuracy: float


class AssessmentAnalyticsResponse(BaseModel):
    total_attempts: int
    average_percentage: float
    average_accuracy: float
    strongest_category: str | None
    weakest_category: str | None
    category_performance: list[dict]
    difficulty_performance: list[DifficultyPerformance]
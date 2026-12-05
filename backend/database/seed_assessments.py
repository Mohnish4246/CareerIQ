from backend.database.database import SessionLocal
from backend.models.assessment_category import AssessmentCategory
from backend.models.assessment_question import AssessmentQuestion


CATEGORIES = [
    {
        "name": "Python",
        "description": "Python programming fundamentals"
    },
    {
        "name": "SQL",
        "description": "SQL and database concepts"
    },
    {
        "name": "Statistics",
        "description": "Statistics and data analysis"
    },
    {
        "name": "Machine Learning",
        "description": "Machine learning fundamentals"
    },
    {
        "name": "Data Science",
        "description": "Data analysis and data science concepts"
    },
    {
        "name": "Problem Solving",
        "description": "Logical and programming problem solving"
    },
    {
        "name": "Aptitude",
        "description": "Quantitative and logical aptitude"
    },
    {
        "name": "Communication",
        "description": "Professional communication"
    }
]


QUESTIONS = {
    "Python": [
        {
            "question": "Which keyword is used to define a function in Python?",
            "option_a": "function",
            "option_b": "def",
            "option_c": "func",
            "option_d": "define",
            "correct_option": "B",
            "difficulty": "easy",
            "marks": 1
        },
        {
            "question": "Which data type stores key-value pairs?",
            "option_a": "List",
            "option_b": "Tuple",
            "option_c": "Dictionary",
            "option_d": "Set",
            "correct_option": "C",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "SQL": [
        {
            "question": "Which SQL command is used to retrieve data?",
            "option_a": "GET",
            "option_b": "SELECT",
            "option_c": "FETCH",
            "option_d": "READ",
            "correct_option": "B",
            "difficulty": "easy",
            "marks": 1
        },
        {
            "question": "Which clause is used to filter rows?",
            "option_a": "WHERE",
            "option_b": "FILTER",
            "option_c": "HAVING",
            "option_d": "LIMIT",
            "correct_option": "A",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "Statistics": [
        {
            "question": "Which measure represents the middle value of ordered data?",
            "option_a": "Mean",
            "option_b": "Median",
            "option_c": "Mode",
            "option_d": "Variance",
            "correct_option": "B",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "Machine Learning": [
        {
            "question": "Which is a supervised learning algorithm?",
            "option_a": "K-Means",
            "option_b": "PCA",
            "option_c": "Linear Regression",
            "option_d": "Apriori",
            "correct_option": "C",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "Data Science": [
        {
            "question": "Which library is commonly used for tabular data manipulation in Python?",
            "option_a": "Pandas",
            "option_b": "Flask",
            "option_c": "FastAPI",
            "option_d": "Requests",
            "correct_option": "A",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "Problem Solving": [
        {
            "question": "What is the first step when solving a programming problem?",
            "option_a": "Write code immediately",
            "option_b": "Understand the problem",
            "option_c": "Deploy the application",
            "option_d": "Optimize the database",
            "correct_option": "B",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "Aptitude": [
        {
            "question": "What is 20% of 100?",
            "option_a": "10",
            "option_b": "15",
            "option_c": "20",
            "option_d": "25",
            "correct_option": "C",
            "difficulty": "easy",
            "marks": 1
        }
    ],

    "Communication": [
        {
            "question": "Which is important in professional communication?",
            "option_a": "Clarity",
            "option_b": "Confusion",
            "option_c": "Ambiguity",
            "option_d": "Ignoring context",
            "correct_option": "A",
            "difficulty": "easy",
            "marks": 1
        }
    ]
}


def seed_assessments():

    db = SessionLocal()

    try:

        category_map = {}

        for category_data in CATEGORIES:

            category = (
                db.query(AssessmentCategory)
                .filter(
                    AssessmentCategory.name
                    == category_data["name"]
                )
                .first()
            )

            if category is None:

                category = AssessmentCategory(
                    **category_data
                )

                db.add(category)
                db.flush()

            category_map[category.name] = category

        for category_name, questions in QUESTIONS.items():

            category = category_map[category_name]

            existing_count = (
                db.query(AssessmentQuestion)
                .filter(
                    AssessmentQuestion.category_id
                    == category.id
                )
                .count()
            )

            if existing_count > 0:
                continue

            for question_data in questions:

                question = AssessmentQuestion(
                    category_id=category.id,
                    **question_data
                )

                db.add(question)

        db.commit()

        print(
            "Assessment categories and questions seeded successfully."
        )

    finally:
        db.close()


if __name__ == "__main__":
    seed_assessments()
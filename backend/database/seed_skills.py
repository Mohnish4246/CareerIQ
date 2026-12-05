from backend.database.database import SessionLocal
from backend.models.skill import Skill


SKILLS = [
    {
        "name": "Python",
        "category": "Programming",
        "description": "Python programming and problem solving"
    },
    {
        "name": "Java",
        "category": "Programming",
        "description": "Java programming"
    },
    {
        "name": "C++",
        "category": "Programming",
        "description": "C++ programming and problem solving"
    },
    {
        "name": "JavaScript",
        "category": "Programming",
        "description": "JavaScript programming"
    },
    {
        "name": "SQL",
        "category": "Database",
        "description": "SQL queries and relational databases"
    },
    {
        "name": "PostgreSQL",
        "category": "Database",
        "description": "PostgreSQL database management"
    },
    {
        "name": "NumPy",
        "category": "Data Science",
        "description": "Numerical computing with Python"
    },
    {
        "name": "Pandas",
        "category": "Data Science",
        "description": "Data manipulation and analysis"
    },
    {
        "name": "Statistics",
        "category": "Data Science",
        "description": "Statistical analysis and concepts"
    },
    {
        "name": "Matplotlib",
        "category": "Data Visualization",
        "description": "Data visualization using Matplotlib"
    },
    {
        "name": "Machine Learning",
        "category": "AI/ML",
        "description": "Machine learning algorithms and workflows"
    },
    {
        "name": "Scikit-learn",
        "category": "AI/ML",
        "description": "Machine learning using Scikit-learn"
    },
    {
        "name": "XGBoost",
        "category": "AI/ML",
        "description": "Gradient boosting using XGBoost"
    },
    {
        "name": "FastAPI",
        "category": "Backend",
        "description": "Building REST APIs using FastAPI"
    },
    {
        "name": "Django",
        "category": "Backend",
        "description": "Web development using Django"
    },
    {
        "name": "REST API",
        "category": "Backend",
        "description": "RESTful API design and development"
    },
    {
        "name": "Git",
        "category": "Tools",
        "description": "Version control using Git"
    },
    {
        "name": "GitHub",
        "category": "Tools",
        "description": "Code collaboration and repository management"
    },
    {
        "name": "Power BI",
        "category": "Data Analytics",
        "description": "Business intelligence and dashboards"
    },
    {
        "name": "Excel",
        "category": "Data Analytics",
        "description": "Spreadsheet analysis and reporting"
    }
]


def seed_skills():
    db = SessionLocal()

    try:
        for skill_data in SKILLS:

            existing = (
                db.query(Skill)
                .filter(
                    Skill.name == skill_data["name"]
                )
                .first()
            )

            if existing:
                continue

            skill = Skill(**skill_data)

            db.add(skill)

        db.commit()

        print("Skills seeded successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_skills()
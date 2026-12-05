from backend.database.database import SessionLocal

from backend.models.skill import Skill
from backend.models.career_role import CareerRole
from backend.models.career_skill import CareerSkill


CAREERS = {
    "Data Analyst": {
        "description": (
            "Analyzes data to generate insights, reports, "
            "dashboards, and business recommendations."
        ),
        "industry": "Data Analytics",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (60, 4),
            "SQL": (75, 5),
            "Pandas": (65, 5),
            "NumPy": (50, 3),
            "Statistics": (75, 5),
            "Matplotlib": (60, 3),
            "Power BI": (70, 5),
            "Excel": (70, 4),
        }
    },

    "Data Scientist": {
        "description": (
            "Uses statistics, machine learning, and data analysis "
            "to solve complex data problems."
        ),
        "industry": "Data Science",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (80, 5),
            "SQL": (70, 4),
            "Pandas": (75, 5),
            "NumPy": (70, 4),
            "Statistics": (85, 5),
            "Machine Learning": (85, 5),
            "Scikit-learn": (80, 5),
        }
    },

    "ML Engineer": {
        "description": (
            "Develops, evaluates, and deploys machine learning "
            "solutions and prediction systems."
        ),
        "industry": "Artificial Intelligence",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (85, 5),
            "SQL": (60, 3),
            "NumPy": (75, 4),
            "Pandas": (70, 4),
            "Statistics": (75, 4),
            "Machine Learning": (90, 5),
            "Scikit-learn": (85, 5),
            "XGBoost": (70, 4),
            "FastAPI": (60, 3),
        }
    },

    "Python Developer": {
        "description": (
            "Builds software applications and backend systems "
            "using Python."
        ),
        "industry": "Software Development",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (85, 5),
            "SQL": (65, 4),
            "FastAPI": (70, 4),
            "Django": (70, 4),
            "REST API": (75, 5),
            "Git": (65, 3),
        }
    },

    "Backend Developer": {
        "description": (
            "Develops server-side applications, APIs, "
            "database systems, and backend services."
        ),
        "industry": "Software Development",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (75, 5),
            "SQL": (75, 5),
            "FastAPI": (75, 4),
            "Django": (75, 4),
            "REST API": (85, 5),
            "Git": (70, 3),
            "PostgreSQL": (70, 4),
        }
    },

    "Data Engineer": {
        "description": (
            "Builds and maintains systems for collecting, "
            "transforming, storing, and processing data."
        ),
        "industry": "Data Engineering",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (75, 5),
            "SQL": (85, 5),
            "PostgreSQL": (80, 4),
            "Pandas": (65, 3),
            "Git": (70, 3),
        }
    },

    "AI Engineer": {
        "description": (
            "Develops AI-powered applications using machine "
            "learning models and intelligent software systems."
        ),
        "industry": "Artificial Intelligence",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "Python": (85, 5),
            "Machine Learning": (85, 5),
            "Scikit-learn": (80, 5),
            "Statistics": (75, 4),
            "FastAPI": (65, 3),
            "Git": (65, 3),
        }
    },

    "Business Intelligence Analyst": {
        "description": (
            "Transforms business data into reports, dashboards, "
            "and actionable insights."
        ),
        "industry": "Business Intelligence",
        "education_level": "Bachelor's or Master's",
        "demand_level": "High",
        "skills": {
            "SQL": (75, 5),
            "Excel": (80, 5),
            "Power BI": (85, 5),
            "Statistics": (65, 3),
            "Python": (50, 2),
        }
    }
}


def seed_careers():

    db = SessionLocal()

    try:

        skill_map = {
            skill.name: skill
            for skill in db.query(Skill).all()
        }

        for career_name, career_data in CAREERS.items():

            career = (
                db.query(CareerRole)
                .filter(
                    CareerRole.name == career_name
                )
                .first()
            )

            if career is None:

                career = CareerRole(
                    name=career_name,
                    description=career_data["description"],
                    industry=career_data["industry"],
                    education_level=career_data["education_level"],
                    demand_level=career_data["demand_level"]
                )

                db.add(career)
                db.flush()

            existing_skill_ids = {
                item.skill_id
                for item in career.skills
            }

            for skill_name, values in career_data["skills"].items():

                required_level, importance = values

                skill = skill_map.get(skill_name)

                if skill is None:
                    print(
                        f"Warning: Skill '{skill_name}' not found."
                    )
                    continue

                if skill.id in existing_skill_ids:
                    continue

                career_skill = CareerSkill(
                    career_id=career.id,
                    skill_id=skill.id,
                    required_level=required_level,
                    importance=importance
                )

                db.add(career_skill)

        db.commit()

        print(
            "Career roles and required skills seeded successfully."
        )

    finally:
        db.close()


if __name__ == "__main__":
    seed_careers()
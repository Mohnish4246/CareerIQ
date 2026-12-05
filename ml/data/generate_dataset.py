import random
from pathlib import Path

import pandas as pd


random.seed(42)


CAREERS = [
    "Data Analyst",
    "Data Scientist",
    "ML Engineer",
    "Python Developer",
    "Backend Developer",
    "Data Engineer",
    "AI Engineer",
    "Business Intelligence Analyst",
]


CAREER_PROFILES = {
    "Data Analyst": {
        "python": (55, 85),
        "sql": (65, 95),
        "statistics": (65, 90),
        "machine_learning": (40, 75),
        "communication": (60, 90),
        "aptitude": (55, 85),
        "problem_solving": (55, 85),
    },

    "Data Scientist": {
        "python": (70, 95),
        "sql": (60, 90),
        "statistics": (75, 98),
        "machine_learning": (70, 95),
        "communication": (55, 85),
        "aptitude": (65, 90),
        "problem_solving": (70, 95),
    },

    "ML Engineer": {
        "python": (75, 98),
        "sql": (50, 80),
        "statistics": (65, 90),
        "machine_learning": (80, 98),
        "communication": (50, 80),
        "aptitude": (65, 90),
        "problem_solving": (75, 98),
    },

    "Python Developer": {
        "python": (80, 98),
        "sql": (50, 80),
        "statistics": (35, 70),
        "machine_learning": (30, 65),
        "communication": (55, 85),
        "aptitude": (55, 85),
        "problem_solving": (65, 95),
    },

    "Backend Developer": {
        "python": (70, 95),
        "sql": (65, 90),
        "statistics": (30, 65),
        "machine_learning": (25, 60),
        "communication": (55, 85),
        "aptitude": (60, 90),
        "problem_solving": (70, 95),
    },

    "Data Engineer": {
        "python": (65, 90),
        "sql": (75, 98),
        "statistics": (50, 80),
        "machine_learning": (35, 70),
        "communication": (50, 80),
        "aptitude": (60, 90),
        "problem_solving": (70, 95),
    },

    "AI Engineer": {
        "python": (75, 98),
        "sql": (45, 75),
        "statistics": (65, 90),
        "machine_learning": (75, 98),
        "communication": (50, 80),
        "aptitude": (65, 90),
        "problem_solving": (75, 98),
    },

    "Business Intelligence Analyst": {
        "python": (40, 70),
        "sql": (65, 90),
        "statistics": (60, 85),
        "machine_learning": (25, 55),
        "communication": (70, 95),
        "aptitude": (55, 85),
        "problem_solving": (55, 85),
    },
}


def random_score(score_range):
    return random.randint(
        score_range[0],
        score_range[1],
    )


def generate_student_row(career):
    profile = CAREER_PROFILES[career]

    row = {
        "cgpa": round(random.uniform(5.5, 9.8), 2),

        "python": random_score(profile["python"]),
        "sql": random_score(profile["sql"]),
        "statistics": random_score(profile["statistics"]),
        "machine_learning": random_score(
            profile["machine_learning"]
        ),

        "communication": random_score(
            profile["communication"]
        ),
        "aptitude": random_score(
            profile["aptitude"]
        ),
        "problem_solving": random_score(
            profile["problem_solving"]
        ),

        "projects": random.randint(0, 6),
        "certifications": random.randint(0, 5),
        "internship": random.randint(0, 1),

        "career": career,
    }

    return row


def main():

    rows = []

    samples_per_career = 150

    for career in CAREERS:

        for _ in range(samples_per_career):
            rows.append(
                generate_student_row(career)
            )

    df = pd.DataFrame(rows)

    output_path = Path(
        "ml/data/raw/career_dataset.csv"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_csv(
        output_path,
        index=False,
    )

    print(
        f"Dataset created successfully: {output_path}"
    )

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print("\nCareer distribution:")
    print(df["career"].value_counts())

    print("\nDataset preview:")
    print(df.head())


if __name__ == "__main__":
    main()
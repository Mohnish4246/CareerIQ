import pandas as pd


def create_features(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    df["technical_skill_average"] = (
        df[
            [
                "python",
                "sql",
                "statistics",
                "machine_learning",
            ]
        ].mean(axis=1)
    )

    df["soft_skill_average"] = (
        df[
            [
                "communication",
                "aptitude",
                "problem_solving",
            ]
        ].mean(axis=1)
    )

    df["experience_score"] = (
        df["projects"] * 10
        + df["certifications"] * 5
        + df["internship"] * 20
    )

    df["experience_score"] = df[
        "experience_score"
    ].clip(upper=100)

    df["overall_skill_score"] = (
        df["technical_skill_average"] * 0.70
        + df["soft_skill_average"] * 0.30
    )

    return df
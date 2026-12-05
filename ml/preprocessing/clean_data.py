from pathlib import Path

import pandas as pd


RAW_PATH = (
    "ml/data/raw/career_dataset.csv"
)

OUTPUT_PATH = (
    "ml/data/processed/cleaned_career_dataset.csv"
)


def clean_data():

    df = pd.read_csv(RAW_PATH)

    print("Original shape:")
    print(df.shape)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Validate score ranges
    score_columns = [
        "python",
        "sql",
        "statistics",
        "machine_learning",
        "communication",
        "aptitude",
        "problem_solving",
    ]

    for column in score_columns:

        df = df[
            (df[column] >= 0)
            & (df[column] <= 100)
        ]

    # Validate CGPA
    df = df[
        (df["cgpa"] >= 0)
        & (df["cgpa"] <= 10)
    ]

    # Validate experience fields
    df = df[df["projects"] >= 0]
    df = df[df["certifications"] >= 0]
    df = df[df["internship"].isin([0, 1])]

    # Reset index
    df = df.reset_index(drop=True)

    Path(OUTPUT_PATH).parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_csv(
        OUTPUT_PATH,
        index=False,
    )

    print("\nCleaned shape:")
    print(df.shape)

    print(
        f"\nCleaned dataset saved to:"
        f"\n{OUTPUT_PATH}"
    )


if __name__ == "__main__":
    clean_data()
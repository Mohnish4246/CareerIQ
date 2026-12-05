import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


DATA_PATH = "ml/data/raw/career_dataset.csv"
EDA_PATH = "ml/data/processed/eda"

Path(EDA_PATH).mkdir(
    parents=True,
    exist_ok=True,
)

def load_data():

    df = pd.read_csv(DATA_PATH)

    print("Dataset loaded successfully.")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    return df


if __name__ == "__main__":

    df = load_data()

    print("\nFirst 5 rows:")
    print(df.head())
    print("\nData Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    print("\nDuplicate Rows:")
    print(df.duplicated().sum())
    print("\nStatistical Summary:")
    print(df.describe())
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

        invalid_count = (
            (df[column] < 0) |
            (df[column] > 100)
        ).sum()

        print(
            f"{column}: "
            f"{invalid_count} invalid values"
        )

    invalid_cgpa = (
        (df["cgpa"] < 0) |
        (df["cgpa"] > 10)
    ).sum()

    print(
        f"\nInvalid CGPA values: {invalid_cgpa}"
    )

    print("\nExperience validation:")

    print(
        "Negative projects:",
        (df["projects"] < 0).sum()
    )

    print(
        "Negative certifications:",
        (df["certifications"] < 0).sum()
    )

    print(
        "Invalid internship values:",
        (~df["internship"].isin([0, 1])).sum()
    )

    print("\nCareer Distribution:")
    print(df["career"].value_counts())

#################################### EDA ######################################
# Visualize career distribution
    plt.figure(figsize=(12, 6))

    sns.countplot(
        data=df,
        y="career",
    )

    plt.title("Career Class Distribution")
    plt.xlabel("Number of Students")
    plt.ylabel("Career")

    plt.tight_layout()

    plt.show()
    plt.savefig(
        f"{EDA_PATH}/career_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


# Visualize CGPA distribution
    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x="cgpa",
        bins=20,
        kde=True,
    )

    plt.title("CGPA Distribution")
    plt.xlabel("CGPA")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.show()
    plt.savefig(
        f"{EDA_PATH}/cgpa_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()

# Skill distributions
    skill_columns = [
        "python",
        "sql",
        "statistics",
        "machine_learning",
    ]


    for column in skill_columns:

        plt.figure(figsize=(8, 5))

        sns.histplot(
            data=df,
            x=column,
            bins=20,
            kde=True,
        )

        plt.title(
            f"{column.title()} Score Distribution"
        )

        plt.xlabel("Score")
        plt.ylabel("Frequency")

        plt.tight_layout()

        plt.show()
    plt.savefig(
        f"{EDA_PATH}/{column.title()}_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()

# Correlation analysis
    numeric_columns = [
        "cgpa",
        "python",
        "sql",
        "statistics",
        "machine_learning",
        "communication",
        "aptitude",
        "problem_solving",
        "projects",
        "certifications",
        "internship",
    ]

    correlation_matrix = df[
        numeric_columns
    ].corr()

    plt.figure(figsize=(12, 9))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
    )

    plt.title("Feature Correlation Matrix")

    plt.tight_layout()

    plt.show()
    plt.savefig(
        f"{EDA_PATH}/feature_correlation_matrix.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()

# Career vs skills
    career_skill_means = (
        df.groupby("career")[
            [
                "python",
                "sql",
                "statistics",
                "machine_learning",
            ]
        ]
        .mean()
    )

    print("\nAverage Skills by Career:")
    print(
        career_skill_means.round(2)
    )


import pandas as pd

from ml.preprocessing.feature_engineering import (
    create_features,
)


df = pd.read_csv(
    "ml/data/raw/career_dataset.csv"
)

df = create_features(df)

print(df.head())

print("\nNew columns:")

print(
    [
        "technical_skill_average",
        "soft_skill_average",
        "experience_score",
        "overall_skill_score",
    ]
)
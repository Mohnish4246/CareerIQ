from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split

from ml.preprocessing.feature_engineering import (
    create_features,
)


DATA_PATH = (
    "ml/data/processed/"
    "cleaned_career_dataset.csv"
)


RANDOM_STATE = 42
TEST_SIZE = 0.20


def prepare_data():

    df = pd.read_csv(DATA_PATH)

    print("Dataset loaded.")
    print(f"Shape: {df.shape}")

    # Feature engineering
    df = create_features(df)

    # Separate features and target
    X = df.drop(
        columns=["career"]
    )

    y = df["career"]

    print("\nFeature columns:")
    print(list(X.columns))

    print("\nTarget classes:")
    print(y.unique())

    # Stratified train/test split
    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=TEST_SIZE,
            random_state=RANDOM_STATE,
            stratify=y,
        )
    )

    print("\nSplit completed.")

    print(
        f"Training samples: {len(X_train)}"
    )

    print(
        f"Testing samples: {len(X_test)}"
    )

    print("\nTraining class distribution:")
    print(y_train.value_counts())

    print("\nTesting class distribution:")
    print(y_test.value_counts())

    return (
        X_train,
        X_test,
        y_train,
        y_test,
    )


if __name__ == "__main__":
    prepare_data()
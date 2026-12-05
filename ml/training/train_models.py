from pathlib import Path

import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, f1_score

from ml.preprocessing.prepare_data import prepare_data


# --------------------------------------------------
# PATHS
# --------------------------------------------------

MODEL_DIR = Path("ml/saved_models/candidates")

RESULTS_PATH = Path(
    "ml/data/processed/model_training_results.csv"
)


# --------------------------------------------------
# BUILD CANDIDATE MODELS
# --------------------------------------------------

def build_models():
    """Create candidate ML models with preprocessing."""

    models = {
        "Logistic Regression": Pipeline([
            ("scaler", StandardScaler()),
            ("model", LogisticRegression(
                max_iter=2000,
                random_state=42,
            )),
        ]),

        "Decision Tree": Pipeline([
            ("model", DecisionTreeClassifier(
                random_state=42,
            )),
        ]),

        "Random Forest": Pipeline([
            ("model", RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                n_jobs=-1,
            )),
        ]),

        "SVM": Pipeline([
            ("scaler", StandardScaler()),
            ("model", SVC(
                kernel="rbf",
                probability=True,
                random_state=42,
            )),
        ]),
    }

    # XGBoost is optional.
    try:
        from xgboost import XGBClassifier

        models["XGBoost"] = Pipeline([
            ("model", XGBClassifier(
                n_estimators=200,
                max_depth=5,
                learning_rate=0.1,
                objective="multi:softprob",
                eval_metric="mlogloss",
                random_state=42,
                n_jobs=-1,
            )),
        ])

    except ImportError:
        print(
            "XGBoost is not installed. "
            "Skipping XGBoost model."
        )

    return models


# --------------------------------------------------
# TRAIN AND EVALUATE MODELS
# --------------------------------------------------

def main():

    # Create output directories.
    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    RESULTS_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Load the same train-test split for all models.
    X_train, X_test, y_train, y_test = prepare_data()

    # Build candidate models.
    models = build_models()

    results = []

    # Train each candidate model.
    for model_name, pipeline in models.items():

        print("\n" + "=" * 60)
        print(f"Training: {model_name}")
        print("=" * 60)

        target_encoder = None

        # ------------------------------------------
        # XGBOOST
        # ------------------------------------------

        if model_name == "XGBoost":

            # Convert career labels into numeric classes.
            target_encoder = LabelEncoder()

            y_train_fit = target_encoder.fit_transform(
                y_train
            )

            # Ensure test labels are known to the encoder.
            y_test_fit = target_encoder.transform(
                y_test
            )

            # Train XGBoost using encoded labels.
            pipeline.fit(
                X_train,
                y_train_fit
            )

            # Predict encoded class labels.
            predicted_encoded = pipeline.predict(
                X_test
            )

            # Convert predictions back to career names.
            predictions = target_encoder.inverse_transform(
                predicted_encoded.astype(int)
            )

            # Save pipeline and encoder together.
            model_bundle = {
                "pipeline": pipeline,
                "target_encoder": target_encoder,
            }

        # ------------------------------------------
        # OTHER MODELS
        # ------------------------------------------

        else:

            # These models can directly handle string labels.
            pipeline.fit(
                X_train,
                y_train
            )

            predictions = pipeline.predict(
                X_test
            )

            model_bundle = pipeline

        # ------------------------------------------
        # EVALUATION
        # ------------------------------------------

        accuracy = accuracy_score(
            y_test,
            predictions
        )

        weighted_f1 = f1_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0
        )

        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"Test Weighted F1: {weighted_f1:.4f}")

        # ------------------------------------------
        # SAVE CANDIDATE MODEL
        # ------------------------------------------

        safe_name = (
            model_name.lower()
            .replace(" ", "_")
        )

        model_path = MODEL_DIR / f"{safe_name}.joblib"

        joblib.dump(
            model_bundle,
            model_path
        )

        print(f"Model saved: {model_path}")

        # ------------------------------------------
        # STORE RESULTS
        # ------------------------------------------

        results.append({
            "model": model_name,
            "test_accuracy": accuracy,
            "test_weighted_f1": weighted_f1,
            "saved_path": str(model_path),
        })

    # --------------------------------------------------
    # MODEL COMPARISON
    # --------------------------------------------------

    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by="test_weighted_f1",
        ascending=False
    )

    # Save comparison results.
    results_df.to_csv(
        RESULTS_PATH,
        index=False
    )

    print("\n" + "=" * 60)
    print("Candidate Model Comparison")
    print("=" * 60)

    print(
        results_df[
            [
                "model",
                "test_accuracy",
                "test_weighted_f1",
            ]
        ].to_string(index=False)
    )

    print(f"\nResults saved to: {RESULTS_PATH}")
    print(f"Candidate models saved in: {MODEL_DIR}")


# --------------------------------------------------
# ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    main()
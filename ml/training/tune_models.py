from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)
from sklearn.preprocessing import LabelEncoder

from ml.preprocessing.prepare_data import prepare_data


RESULTS_DIR = Path("ml/evaluation/results")
MODEL_DIR = Path("ml/saved_models")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)


def tune_random_forest(X_train, y_train, cv):
    """Tune Random Forest using training data only."""

    pipeline = Pipeline([
        ("model", RandomForestClassifier(
            random_state=42,
            n_jobs=-1,
        )),
    ])

    param_grid = {
        "model__n_estimators": [200, 300],
        "model__max_depth": [None, 15, 25],
        "model__min_samples_split": [2, 5],
        "model__min_samples_leaf": [1, 2],
    }

    search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        scoring="f1_weighted",
        cv=cv,
        n_jobs=-1,
        refit=True,
        verbose=1,
    )

    search.fit(X_train, y_train)

    return search


def tune_xgboost(X_train, y_train, cv):
    """Tune XGBoost using encoded target labels."""

    from xgboost import XGBClassifier

    label_encoder = LabelEncoder()
    y_train_encoded = label_encoder.fit_transform(y_train)

    pipeline = Pipeline([
        ("model", XGBClassifier(
            objective="multi:softprob",
            eval_metric="mlogloss",
            random_state=42,
            n_jobs=1,
        )),
    ])

    param_grid = {
        "model__n_estimators": [150, 250],
        "model__max_depth": [3, 5],
        "model__learning_rate": [0.05, 0.1],
        "model__subsample": [0.8, 1.0],
    }

    search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        scoring="f1_weighted",
        cv=cv,
        n_jobs=-1,
        refit=True,
        verbose=1,
    )

    search.fit(X_train, y_train_encoded)

    return search, label_encoder


def evaluate_on_test(model, X_test, y_test, label_encoder=None):
    """Evaluate the tuned model on the held-out test set."""

    predictions = model.predict(X_test)

    if label_encoder is not None:
        predictions = label_encoder.inverse_transform(
            predictions.astype(int)
        )

    return {
        "test_accuracy": accuracy_score(y_test, predictions),
        "test_precision_weighted": precision_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        ),
        "test_recall_weighted": recall_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        ),
        "test_f1_weighted": f1_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        ),
        "test_f1_macro": f1_score(
            y_test,
            predictions,
            average="macro",
            zero_division=0,
        ),
    }


def main():
    X_train, X_test, y_train, y_test = prepare_data()

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )

    results = []

    # -----------------------------
    # Random Forest tuning
    # -----------------------------
    print("\nTuning Random Forest...")

    rf_search = tune_random_forest(
        X_train,
        y_train,
        cv,
    )

    print("\nRandom Forest best CV F1:")
    print(rf_search.best_score_)

    print("\nRandom Forest best parameters:")
    print(rf_search.best_params_)

    rf_metrics = evaluate_on_test(
        rf_search.best_estimator_,
        X_test,
        y_test,
    )

    rf_bundle = {
        "model": rf_search.best_estimator_,
        "model_name": "Random Forest",
        "best_params": rf_search.best_params_,
        "cv_weighted_f1": rf_search.best_score_,
        "feature_columns": list(X_train.columns),
    }

    joblib.dump(
        rf_bundle,
        MODEL_DIR / "random_forest_tuned.joblib",
    )

    results.append({
        "model": "Random Forest",
        "best_cv_weighted_f1": rf_search.best_score_,
        **rf_metrics,
    })

    # -----------------------------
    # XGBoost tuning
    # -----------------------------
    print("\nTuning XGBoost...")

    xgb_search, xgb_encoder = tune_xgboost(
        X_train,
        y_train,
        cv,
    )

    print("\nXGBoost best CV F1:")
    print(xgb_search.best_score_)

    print("\nXGBoost best parameters:")
    print(xgb_search.best_params_)

    xgb_metrics = evaluate_on_test(
        xgb_search.best_estimator_,
        X_test,
        y_test,
        label_encoder=xgb_encoder,
    )

    xgb_bundle = {
        "model": xgb_search.best_estimator_,
        "model_name": "XGBoost",
        "target_encoder": xgb_encoder,
        "best_params": xgb_search.best_params_,
        "cv_weighted_f1": xgb_search.best_score_,
        "feature_columns": list(X_train.columns),
    }

    joblib.dump(
        xgb_bundle,
        MODEL_DIR / "xgboost_tuned.joblib",
    )

    results.append({
        "model": "XGBoost",
        "best_cv_weighted_f1": xgb_search.best_score_,
        **xgb_metrics,
    })

    # -----------------------------
    # Save comparison
    # -----------------------------
    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by="best_cv_weighted_f1",
        ascending=False,
    )

    output_path = RESULTS_DIR / "tuned_model_comparison.csv"
    results_df.to_csv(output_path, index=False)

    print("\n" + "=" * 70)
    print("TUNED MODEL COMPARISON")
    print("=" * 70)

    print(results_df.to_string(index=False))
    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
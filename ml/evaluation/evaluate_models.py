from pathlib import Path

import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)
from sklearn.preprocessing import LabelEncoder

from ml.preprocessing.prepare_data import prepare_data
from ml.training.train_models import build_models


# Paths
CANDIDATE_DIR = Path("ml/saved_models/candidates")
EVALUATION_DIR = Path("ml/evaluation/results")

EVALUATION_DIR.mkdir(parents=True, exist_ok=True)


def load_candidate_model(model_name):
    """Load a candidate model saved during Stage 17."""

    file_name = model_name.lower().replace(" ", "_") + ".joblib"
    model_path = CANDIDATE_DIR / file_name

    if not model_path.exists():
        raise FileNotFoundError(
            f"Candidate model not found: {model_path}"
        )

    return joblib.load(model_path)


def unwrap_model(model_bundle):
    """
    Stage 17 may have saved either:
    - a sklearn Pipeline directly, or
    - a dictionary containing pipeline and target_encoder.
    """

    if isinstance(model_bundle, dict) and "pipeline" in model_bundle:
        return model_bundle["pipeline"], model_bundle.get("target_encoder")

    return model_bundle, None


def main():
    X_train, X_test, y_train, y_test = prepare_data()

    # Fixed career label order for consistent confusion matrices.
    career_labels = sorted(y_train.unique())

    # Use stratified folds so each fold retains class proportions.
    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )

    candidate_models = build_models()

    comparison_rows = []

    for model_name, model_template in candidate_models.items():
        print("\n" + "=" * 70)
        print(f"Evaluating: {model_name}")
        print("=" * 70)

        # XGBoost requires numeric class labels.
        is_xgboost = model_name == "XGBoost"

        if is_xgboost:
            label_encoder = LabelEncoder()
            y_train_for_cv = label_encoder.fit_transform(y_train)
            y_test_for_model = label_encoder.transform(y_test)
        else:
            label_encoder = None
            y_train_for_cv = y_train
            y_test_for_model = y_test

        # Cross-validation uses only the training split.
        cv_model = clone(model_template)

        cv_scores = cross_val_score(
            cv_model,
            X_train,
            y_train_for_cv,
            cv=cv,
            scoring="f1_weighted",
            n_jobs=None,
        )

        cv_mean = cv_scores.mean()
        cv_std = cv_scores.std()

        print(
            "5-Fold CV Weighted F1: "
            f"{cv_mean:.4f} ± {cv_std:.4f}"
        )
        print("Fold scores:", [round(score, 4) for score in cv_scores])

        # Load the fitted Stage 17 candidate for held-out test evaluation.
        saved_bundle = load_candidate_model(model_name)
        saved_model, saved_encoder = unwrap_model(saved_bundle)

        predictions = saved_model.predict(X_test)

        # Decode XGBoost's numeric predictions back to career names.
        if is_xgboost:
            encoder_to_use = saved_encoder or label_encoder
            predictions = encoder_to_use.inverse_transform(
                predictions.astype(int)
            )

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        )
        recall = recall_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        )
        weighted_f1 = f1_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        )
        macro_f1 = f1_score(
            y_test,
            predictions,
            average="macro",
            zero_division=0,
        )

        print(f"Test Accuracy:  {accuracy:.4f}")
        print(f"Test Precision: {precision:.4f}")
        print(f"Test Recall:    {recall:.4f}")
        print(f"Test Weighted F1: {weighted_f1:.4f}")
        print(f"Test Macro F1:    {macro_f1:.4f}")

        # Per-career classification report.
        report = classification_report(
            y_test,
            predictions,
            labels=career_labels,
            target_names=career_labels,
            zero_division=0,
            output_dict=True,
        )

        report_df = pd.DataFrame(report).transpose()
        report_path = (
            EVALUATION_DIR
            / f"{model_name.lower().replace(' ', '_')}_classification_report.csv"
        )
        report_df.to_csv(report_path)

        # Confusion matrix: rows = actual, columns = predicted.
        cm = confusion_matrix(
            y_test,
            predictions,
            labels=career_labels,
        )

        cm_df = pd.DataFrame(
            cm,
            index=career_labels,
            columns=career_labels,
        )

        cm_path = (
            EVALUATION_DIR
            / f"{model_name.lower().replace(' ', '_')}_confusion_matrix.csv"
        )
        cm_df.to_csv(cm_path)

        # Save confusion matrix plot.
        display = ConfusionMatrixDisplay(
            confusion_matrix=cm,
            display_labels=career_labels,
        )

        fig, ax = plt.subplots(figsize=(11, 9))
        display.plot(
            ax=ax,
            xticks_rotation=45,
            values_format="d",
            colorbar=False,
        )
        ax.set_title(f"{model_name} — Confusion Matrix")
        fig.tight_layout()

        plot_path = (
            EVALUATION_DIR
            / f"{model_name.lower().replace(' ', '_')}_confusion_matrix.png"
        )
        fig.savefig(plot_path, dpi=150)
        plt.close(fig)

        comparison_rows.append({
            "model": model_name,
            "cv_weighted_f1_mean": cv_mean,
            "cv_weighted_f1_std": cv_std,
            "test_accuracy": accuracy,
            "test_weighted_precision": precision,
            "test_weighted_recall": recall,
            "test_weighted_f1": weighted_f1,
            "test_macro_f1": macro_f1,
        })

    # Save cross-model comparison.
    comparison_df = pd.DataFrame(comparison_rows)

    comparison_df = comparison_df.sort_values(
        by="cv_weighted_f1_mean",
        ascending=False,
    )

    comparison_path = EVALUATION_DIR / "model_evaluation_comparison.csv"
    comparison_df.to_csv(comparison_path, index=False)

    print("\n" + "=" * 70)
    print("FINAL EVALUATION COMPARISON")
    print("=" * 70)

    print(comparison_df.to_string(index=False))
    print(f"\nEvaluation files saved in: {EVALUATION_DIR}")


if __name__ == "__main__":
    main()
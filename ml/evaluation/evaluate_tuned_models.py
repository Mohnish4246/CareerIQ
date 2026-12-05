from pathlib import Path

import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)

from ml.preprocessing.prepare_data import prepare_data


MODEL_DIR = Path("ml/saved_models")
RESULTS_DIR = Path("ml/evaluation/results")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def load_tuned_model(model_name):
    """Load a tuned model bundle."""

    model_path = MODEL_DIR / f"{model_name.lower().replace(' ', '_')}_tuned.joblib"

    if not model_path.exists():
        raise FileNotFoundError(
            f"Tuned model not found: {model_path}"
        )

    bundle = joblib.load(model_path)

    return bundle


def evaluate_tuned_model(model_name, bundle, X_test, y_test, career_labels):
    """Evaluate a tuned model and save detailed outputs."""

    model = bundle["model"]
    target_encoder = bundle.get("target_encoder")

    predictions = model.predict(X_test)

    # Decode XGBoost predictions to career names.
    if target_encoder is not None:
        predictions = target_encoder.inverse_transform(
            predictions.astype(int)
        )

    # Overall metrics.
    metrics = {
        "model": f"{model_name} (Tuned)",
        "test_accuracy": accuracy_score(y_test, predictions),
        "test_weighted_precision": precision_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        ),
        "test_weighted_recall": recall_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        ),
        "test_weighted_f1": f1_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0,
        ),
        "test_macro_f1": f1_score(
            y_test,
            predictions,
            average="macro",
            zero_division=0,
        ),
        "best_cv_weighted_f1": bundle.get("cv_weighted_f1"),
    }

    print("\n" + "=" * 70)
    print(f"{model_name} — Tuned Model Evaluation")
    print("=" * 70)

    for metric_name, value in metrics.items():
        if metric_name != "model":
            print(f"{metric_name}: {value:.4f}")

    # Classification report.
    report = classification_report(
        y_test,
        predictions,
        labels=career_labels,
        target_names=career_labels,
        zero_division=0,
        output_dict=True,
    )

    report_df = pd.DataFrame(report).transpose()

    report_path = RESULTS_DIR / (
        f"{model_name.lower().replace(' ', '_')}_tuned_classification_report.csv"
    )

    report_df.to_csv(report_path)

    # Confusion matrix.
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

    cm_path = RESULTS_DIR / (
        f"{model_name.lower().replace(' ', '_')}_tuned_confusion_matrix.csv"
    )

    cm_df.to_csv(cm_path)

    # Confusion matrix plot.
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

    ax.set_title(f"{model_name} (Tuned) — Confusion Matrix")
    fig.tight_layout()

    plot_path = RESULTS_DIR / (
        f"{model_name.lower().replace(' ', '_')}_tuned_confusion_matrix.png"
    )

    fig.savefig(plot_path, dpi=150)
    plt.close(fig)

    print(f"\nClassification report saved: {report_path}")
    print(f"Confusion matrix saved: {cm_path}")
    print(f"Confusion matrix plot saved: {plot_path}")

    return metrics


def main():
    X_train, X_test, y_train, y_test = prepare_data()

    career_labels = sorted(y_train.unique())

    tuned_models = [
        "Random Forest",
        "XGBoost",
    ]

    results = []

    for model_name in tuned_models:
        bundle = load_tuned_model(model_name)

        metrics = evaluate_tuned_model(
            model_name,
            bundle,
            X_test,
            y_test,
            career_labels,
        )

        results.append(metrics)

    # Save tuned model evaluation comparison.
    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by="test_weighted_f1",
        ascending=False,
    )

    output_path = RESULTS_DIR / "tuned_model_detailed_evaluation.csv"

    results_df.to_csv(
        output_path,
        index=False,
    )

    print("\n" + "=" * 70)
    print("TUNED MODEL DETAILED EVALUATION")
    print("=" * 70)

    print(results_df.to_string(index=False))
    print(f"\nResults saved: {output_path}")


if __name__ == "__main__":
    main()
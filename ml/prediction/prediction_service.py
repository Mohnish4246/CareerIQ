
from pathlib import Path

import joblib
import pandas as pd
import xgboost as xgb

from ml.preprocessing.feature_engineering import create_features


MODEL_PATH = Path("ml/saved_models/xgboost_tuned.joblib")


class CareerPredictionService:

    def __init__(self):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found: {MODEL_PATH}"
            )

        self.bundle = joblib.load(MODEL_PATH)
        self.model = self.bundle["model"]
        self.label_encoder = self.bundle["target_encoder"]
        self.feature_columns = self.bundle["feature_columns"]

        self.xgb_model = self.model.named_steps["model"]
        self.booster = self.xgb_model.get_booster()

        self.feature_labels = {
            "cgpa": "CGPA",
            "python": "Python",
            "sql": "SQL",
            "statistics": "Statistics",
            "machine_learning": "Machine Learning",
            "communication": "Communication",
            "aptitude": "Aptitude",
            "problem_solving": "Problem Solving",
            "projects": "Projects",
            "certifications": "Certifications",
            "internship": "Internship Experience",
            "technical_skill_average": "Technical Skill Average",
            "soft_skill_average": "Soft Skill Average",
            "experience_score": "Experience Score",
            "overall_skill_score": "Overall Skill Score",
        }

    def _prepare_input(self, student_data):
        input_df = pd.DataFrame([student_data])
        engineered_df = create_features(input_df)

        X = engineered_df.reindex(
            columns=self.feature_columns,
            fill_value=0,
        )

        return X

    def predict(self, student_data):
        """Backward-compatible prediction method."""
        X = self._prepare_input(student_data)

        predicted_encoded = int(
            self.model.predict(X).astype(int)[0]
        )

        return self.label_encoder.inverse_transform(
            [predicted_encoded]
        )[0]

    def _build_student_insights(self, student_data):
        strengths = []
        suggestions = []

        score_fields = {
            "python": "Python",
            "sql": "SQL",
            "statistics": "Statistics",
            "machine_learning": "Machine Learning",
            "communication": "Communication",
            "aptitude": "Aptitude",
            "problem_solving": "Problem Solving",
        }

        for field, label in score_fields.items():
            score = float(student_data.get(field, 0))

            if score >= 75:
                strengths.append(
                    f"{label}: Strong performance ({score:.0f}/100)."
                )

            elif score < 50:
                suggestions.append(
                    f"Improve {label} through structured learning "
                    f"and practical exercises. Current score: "
                    f"{score:.0f}/100."
                )

        cgpa = float(student_data.get("cgpa", 0))

        if cgpa >= 8:
            strengths.append(
                f"Academic performance: Good CGPA ({cgpa:.2f}/10)."
            )
        elif cgpa < 6.5:
            suggestions.append(
                "Work on strengthening your academic fundamentals "
                "and improving your semester performance."
            )

        projects = int(student_data.get("projects", 0))

        if projects >= 3:
            strengths.append(
                f"Practical experience: You have completed "
                f"{projects} projects."
            )
        elif projects < 2:
            suggestions.append(
                "Build more practical projects and add them to "
                "your portfolio to demonstrate your abilities."
            )

        certifications = int(
            student_data.get("certifications", 0)
        )

        if certifications >= 2:
            strengths.append(
                f"Professional learning: You have "
                f"{certifications} certifications."
            )
        elif certifications == 0:
            suggestions.append(
                "Consider completing relevant certifications "
                "to strengthen your subject knowledge."
            )

        internship = int(student_data.get("internship", 0))

        if internship == 1:
            strengths.append(
                "Industry exposure: You have internship experience."
            )
        else:
            suggestions.append(
                "Look for internships or practical training "
                "opportunities to gain industry exposure."
            )

        if not strengths:
            strengths.append(
                "Your profile provides a starting point for "
                "building career-related strengths."
            )

        if not suggestions:
            suggestions.append(
                "Continue developing your skills through advanced "
                "projects, practical work and continuous learning."
            )

        return strengths, suggestions

    def predict_with_explanation(self, student_data, top_n=5):
        X = self._prepare_input(student_data)

        predicted_encoded = int(
            self.model.predict(X).astype(int)[0]
        )

        predicted_career = self.label_encoder.inverse_transform(
            [predicted_encoded]
        )[0]

        dmatrix = xgb.DMatrix(
            X,
            feature_names=list(self.feature_columns),
        )

        contributions = self.booster.predict(
            dmatrix,
            pred_contribs=True,
        )

        n_classes = len(self.label_encoder.classes_)
        n_features = len(self.feature_columns)

        if contributions.ndim == 3:
            class_contributions = contributions[
                0, predicted_encoded, :
            ]

        elif contributions.ndim == 2:
            if contributions.shape == (
                n_classes,
                n_features + 1
            ):
                class_contributions = contributions[
                    predicted_encoded, :
                ]

            elif contributions.shape[0] == 1:
                class_contributions = contributions[0]

            else:
                raise ValueError(
                    "Unexpected XGBoost contribution output shape."
                )

        else:
            raise ValueError(
                "Unexpected XGBoost contribution output dimensions."
            )

        feature_values = class_contributions[:n_features]

        factors = []

        for feature, contribution, value in zip(
            self.feature_columns,
            feature_values,
            X.iloc[0].tolist(),
        ):
            contribution = float(contribution)

            factors.append({
                "feature": str(feature),
                "contribution": contribution,
                "direction": (
                    "positive"
                    if contribution >= 0
                    else "negative"
                ),
                "feature_value": float(value),
            })

        factors.sort(
            key=lambda item: abs(item["contribution"]),
            reverse=True,
        )

        strengths, suggestions = (
            self._build_student_insights(student_data)
        )

        return {
            "predicted_career": str(predicted_career),
            "explanation": {
                "method": (
                    "XGBoost feature contributions "
                    "(raw-margin scale)"
                ),
                "top_factors": factors[:top_n],
                "strengths": strengths,
                "improvement_suggestions": suggestions,
            },
        }


career_prediction_service = CareerPredictionService()

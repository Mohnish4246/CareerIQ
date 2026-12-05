from ml.prediction.prediction_service import (
    career_prediction_service,
)


# Sample student data
student_data = {
    "cgpa": 8.2,
    "python": 85,
    "sql": 78,
    "statistics": 80,
    "machine_learning": 88,
    "communication": 75,
    "aptitude": 82,
    "problem_solving": 84,
    "projects": 4,
    "certifications": 2,
    "internship": 1,
}


# Get career prediction
predicted_career = career_prediction_service.predict(
    student_data
)

print("\nStudent Career Prediction")
print("-" * 35)
print("Predicted Career:", predicted_career)
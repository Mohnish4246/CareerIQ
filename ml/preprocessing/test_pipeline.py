from ml.preprocessing.prepare_data import (
    prepare_data,
)

from ml.preprocessing.pipeline import (
    create_preprocessing_pipeline,
)


X_train, X_test, y_train, y_test = (
    prepare_data()
)

pipeline = create_preprocessing_pipeline()

# Fit ONLY on training data
X_train_scaled = pipeline.fit_transform(
    X_train
)

# Transform test data using
# the already-fitted scaler
X_test_scaled = pipeline.transform(
    X_test
)

print(
    "\nOriginal training shape:",
    X_train.shape,
)

print(
    "Scaled training shape:",
    X_train_scaled.shape,
)

print(
    "Original testing shape:",
    X_test.shape,
)

print(
    "Scaled testing shape:",
    X_test_scaled.shape,
)
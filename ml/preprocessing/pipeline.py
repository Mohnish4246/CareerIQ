from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def create_preprocessing_pipeline():

    pipeline = Pipeline(
        steps=[
            (
                "scaler",
                StandardScaler(),
            )
        ]
    )

    return pipeline
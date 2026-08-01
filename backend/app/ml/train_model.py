import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


FEATURE_COLUMNS = [
    "age",
    "sex",
    "chest_pain_type",
    "resting_bp",
    "cholesterol",
    "fasting_bs",
    "rest_ecg",
    "max_hr",
    "exercise_angina",
    "st_depression",
    "st_slope",
    "num_vessels",
    "thal",
]
TARGET_COLUMN = "target"


def create_synthetic_dataset(n_samples: int = 500) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    data = {
        "age": rng.integers(29, 78, size=n_samples),
        "sex": rng.integers(0, 2, size=n_samples),
        "chest_pain_type": rng.integers(0, 4, size=n_samples),
        "resting_bp": rng.integers(94, 200, size=n_samples),
        "cholesterol": rng.integers(126, 564, size=n_samples),
        "fasting_bs": rng.integers(0, 2, size=n_samples),
        "rest_ecg": rng.integers(0, 3, size=n_samples),
        "max_hr": rng.integers(71, 202, size=n_samples),
        "exercise_angina": rng.integers(0, 2, size=n_samples),
        "st_depression": rng.uniform(0.0, 6.2, size=n_samples),
        "st_slope": rng.integers(0, 3, size=n_samples),
        "num_vessels": rng.integers(0, 4, size=n_samples),
        "thal": rng.integers(0, 3, size=n_samples),
    }
    df = pd.DataFrame(data)
    df[TARGET_COLUMN] = ((df["age"] > 50).astype(int) + df["cholesterol"].gt(240).astype(int) + df["exercise_angina"]).clip(0, 1)
    return df


def build_preprocessor() -> ColumnTransformer:
    numeric_features = [
        "age",
        "resting_bp",
        "cholesterol",
        "max_hr",
        "st_depression",
    ]
    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_features = [
        "sex",
        "chest_pain_type",
        "fasting_bs",
        "rest_ecg",
        "exercise_angina",
        "st_slope",
        "num_vessels",
        "thal",
    ]
    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )


def build_model_pipeline() -> Pipeline:
    return Pipeline([
        ("preprocessor", build_preprocessor()),
        ("classifier", RandomForestClassifier(n_estimators=100, random_state=42)),
    ])


def train_and_export_model(data_path: str = None):
    if data_path:
        df = pd.read_csv(data_path)
    else:
        df = create_synthetic_dataset()

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    pipeline = build_model_pipeline()
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print("Model evaluation")
    print(f"Accuracy: {accuracy:.4f}")
    print(classification_report(y_test, y_pred, zero_division=0))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    artifact_path = Path(__file__).parent / "model_pipeline.joblib"
    joblib.dump(pipeline, artifact_path)
    print(f"Saved trained pipeline to {artifact_path}")


if __name__ == "__main__":
    train_and_export_model()

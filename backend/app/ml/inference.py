import joblib
from typing import Dict, Tuple
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "model_pipeline.joblib"
PIPELINE = None


def load_artifacts():
    global PIPELINE
    if MODEL_PATH.exists():
        PIPELINE = joblib.load(MODEL_PATH)
    else:
        raise RuntimeError("Model artifacts not found. Run backend/app/ml/train_model.py first.")


def model_predict(input_data: Dict[str, float]) -> Tuple[str, float]:
    global PIPELINE
    if PIPELINE is None:
        load_artifacts()

    features = [
        input_data["age"],
        input_data["sex"],
        input_data["chest_pain_type"],
        input_data["resting_bp"],
        input_data["cholesterol"],
        input_data["fasting_bs"],
        input_data["rest_ecg"],
        input_data["max_hr"],
        input_data["exercise_angina"],
        input_data["st_depression"],
        input_data["st_slope"],
        input_data["num_vessels"],
        input_data["thal"],
    ]
    proba = PIPELINE.predict_proba([features])[0]
    label = int(PIPELINE.predict([features])[0])
    return ("Positive" if label == 1 else "Negative", float(max(proba)))

from pathlib import Path

import joblib

from .preprocess import clean_text

MODEL_PATH = Path(__file__).parent / "spam_model.pkl"
_model = None


def inference(data: str) -> dict:
    """Return the label and spam probability for one message."""
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    spam_probability = float(_model.predict_proba([clean_text(data)])[0][1])
    return {
        "label": "Spam" if spam_probability >= 0.5 else "Ham",
        "spam_probability": spam_probability,
    }

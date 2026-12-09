"""
Skeleton scikit-learn Pipeline end-to-end (Task 6.1 — Minggu 14).
Akan menggabungkan preprocessor dari src/preprocessing.py dan model terbaik dari MLE.
"""
from sklearn.pipeline import Pipeline
from src.preprocessing import build_preprocessor


def create_pipeline(feature_names, estimator):
    preprocessor = build_preprocessor(feature_names)
    return Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", estimator),
    ])

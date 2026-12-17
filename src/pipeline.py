"""
Skeleton scikit-learn Pipeline end-to-end (Task 6.1 — Minggu 14).
Akan menggabungkan preprocessor dari src/preprocessing.py dan model terbaik dari MLE.
"""

from pathlib import Path
from typing import List
import joblib
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

from src.preprocessing import RANDOM_STATE, build_preprocessor

def get_candidate_estimators():
    """Mengembalikan kamus estimator dasar sesuai PID Kelompok 4."""
    return {
        "logreg": LogisticRegression(
            class_weight="balanced", max_iter=2000, random_state=RANDOM_STATE
        ),
        "rf": RandomForestClassifier(
            class_weight="balanced", random_state=RANDOM_STATE
        ),
        "svm": SVC(
            class_weight="balanced", probability=True, random_state=RANDOM_STATE
        ),
    }


def create_pipeline(feature_names, estimator) -> Pipeline:
    "Membuat pipeline scikit-learn yang menggabungkan preprocessor dan estimator."
    preprocessor = build_preprocessor(feature_names)
    return Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", estimator),
    ])

def save_pipeline(pipe: Pipeline, output_path: str | Path) -> Path:
    "Menyimpan Pipeline terlatih ke format .joblib (Task 6.4)."
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipe, path)
    return path

def load_pipeline(model_path: str | Path) -> Pipeline:
    "Memuat Pipeline terlatih dari file .joblib."
    return joblib.load(Path(model_path))

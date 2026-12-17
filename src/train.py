"""Script pelatihan dan penyimpanan model .joblib (Task 6.1 & 6.4 — Minggu 14)."""
import sys
from pathlib import Path
import pandas as pd
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.metrics import f1_score, recall_score, precision_score

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.preprocessing import (
    RANDOM_STATE,
    load_raw_data,
    get_feature_target_split,
    get_cv_splitter,
)
from src.pipeline import create_pipeline, get_candidate_estimators, save_pipeline


def train_experiment(df: pd.DataFrame, include_socioeconomic: bool, model_key: str, param_grid: dict):
    X, y, _ = get_feature_target_split(df, include_socioeconomic=include_socioeconomic)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE
    )

    estimator = get_candidate_estimators()[model_key]
    pipe = create_pipeline(list(X.columns), estimator)
    cv = get_cv_splitter("stratified", n_splits=5)

    search = GridSearchCV(
        pipe,
        param_grid=param_grid,
        scoring="f1",
        cv=cv,
        n_jobs=-1,
        refit=True,
    )
    search.fit(X_train, y_train)
    best_pipe = search.best_estimator_

    y_pred = best_pipe.predict(X_test)
    metrics = {
        "cv_f1": round(float(search.best_score_), 4),
        "test_f1": round(float(f1_score(y_test, y_pred, zero_division=0)), 4),
        "test_precision": round(float(precision_score(y_test, y_pred, zero_division=0)), 4),
        "test_recall": round(float(recall_score(y_test, y_pred, zero_division=0)), 4),
        "best_params": search.best_params_,
    }
    return best_pipe, metrics


def main():
    data_path = ROOT / "data" / "raw" / "master_features_v4.csv"
    df = load_raw_data(str(data_path))

    configs = [
        {
            "name": "Experiment 1 (29 Fitur + Sosioekonomi)",
            "include_socio": True,
            "model_key": "logreg",
            "param_grid": {
                "classifier__C": [0.05, 0.1, 0.5, 1.0, 5.0],
                "classifier__penalty": ["l1", "l2"],
                "classifier__solver": ["liblinear"],
            },
            "out_path": ROOT / "models" / "best_pipeline_exp1.joblib",
        },
        {
            "name": "Experiment 2 (23 Fitur Non-Sosioekonomi)",
            "include_socio": False,
            "model_key": "rf",
            "param_grid": {
                "classifier__n_estimators": [100, 200],
                "classifier__max_depth": [3, 5, 7],
                "classifier__min_samples_leaf": [2, 4],
            },
            "out_path": ROOT / "models" / "best_pipeline_exp2.joblib",
        },
    ]

    for cfg in configs:
        print(f"Melatih {cfg['name']}...")
        best_pipe, metrics = train_experiment(
            df,
            include_socioeconomic=cfg["include_socio"],
            model_key=cfg["model_key"],
            param_grid=cfg["param_grid"],
        )
        saved = save_pipeline(best_pipe, cfg["out_path"])
        print(f"  Tersimpan -> {saved.relative_to(ROOT)}")
        print(f"  Metrik    -> {metrics}\n")


if __name__ == "__main__":
    main()

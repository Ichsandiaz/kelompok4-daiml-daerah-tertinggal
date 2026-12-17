"""Script evaluasi metrik dan generalisasi lintas wilayah (Task 6.1 — Minggu 14)."""

import sys
from pathlib import Path
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.preprocessing import (
    RANDOM_STATE,
    load_raw_data,
    get_feature_target_split,
    get_cv_splitter,
)
from src.pipeline import load_pipeline


def evaluate_saved_pipeline(df: pd.DataFrame, model_path: Path, include_socioeconomic: bool, label: str):
    X, y, groups = get_feature_target_split(df, include_socioeconomic=include_socioeconomic)
    _, X_test, _, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE
    )

    pipe = load_pipeline(model_path)
    y_pred = pipe.predict(X_test)
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

    gkf = get_cv_splitter("group", n_splits=5)
    gkf_scores = cross_val_score(clone(pipe), X, y, cv=gkf, groups=groups, scoring="f1")

    return {
        "Skenario": label,
        "Model": type(pipe.named_steps["classifier"]).__name__,
        "Jumlah Fitur": X.shape[1],
        "Test Accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "Test Precision": round(float(precision_score(y_test, y_pred, zero_division=0)), 4),
        "Test Recall": round(float(recall_score(y_test, y_pred, zero_division=0)), 4),
        "Test F1": round(float(f1_score(y_test, y_pred, zero_division=0)), 4),
        "TP/FP/FN/TN": f"{tp}/{fp}/{fn}/{tn}",
        "GroupKFold F1 Mean": round(float(gkf_scores.mean()), 4),
    }


def main():
    df = load_raw_data(str(ROOT / "data" / "raw" / "master_features_v4.csv"))

    results = [
        evaluate_saved_pipeline(
            df,
            ROOT / "models" / "best_pipeline_exp1.joblib",
            include_socioeconomic=True,
            label="Exp 1 (29 Fitur + Sosioekonomi)",
        ),
        evaluate_saved_pipeline(
            df,
            ROOT / "models" / "best_pipeline_exp2.joblib",
            include_socioeconomic=False,
            label="Exp 2 (23 Fitur Geospasial/Infra)",
        ),
    ]

    res_df = pd.DataFrame(results)
    out_csv = ROOT / "reports" / "pipeline_evaluation_t13.csv"
    res_df.to_csv(out_csv, index=False)

    print("\n=== HASIL EVALUASI PIPELINE T-13 ===")
    print(res_df.to_string(index=False))
    print(f"\nRingkasan disimpan ke: {out_csv.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

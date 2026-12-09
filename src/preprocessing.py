"""
Modul Preprocessing & Skema Split Anti-Leakage (Task 2.3 & 2.4)
Kelompok 4 DAIML - Topik 17: Prediksi Status Daerah Tertinggal di Indonesia
"""

from typing import Tuple, List
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold, GroupKFold

RANDOM_STATE = 42

TARGET_BINARY = "is_tertinggal"
TARGET_MULTICLASS = "tertinggal_status"
GROUP_COL = "prov_name"

# Kolom yang wajib dibuang dari fitur latih untuk mencegah data leakage & noise
DROP_ALWAYS = [
    "bps_kabkota_code",
    "kabkota_name",
    "prov_name",
    "shapeName",
    "crosswalk_match_type",
    "crosswalk_match_score",
    "tertinggal_status",
    "is_tertinggal",
    # Kolom konstan (varians = 0 di seluruh 514 baris)
    "ntl_no_data",
    "elevation_no_data",
    "landcover_no_data",
    "solar_zonal_fallback",
    "weather_zonal_fallback",
    "wind_no_data",
    "pct_moss_lichen",
    "centroid_type",
]

SOCIOECONOMIC_COLS = [
    "ipm_2023",
    "ipm_2024",
    "ppm_2023",
    "ppm_2024",
    "population_2023",
    "population_2024",
]


def load_raw_data(filepath: str = "data/raw/master_features_v4.csv") -> pd.DataFrame:
    """Membaca dataset mentah."""
    return pd.read_csv(filepath)


def get_feature_target_split(
    df: pd.DataFrame,
    include_socioeconomic: bool = True,
    target_col: str = TARGET_BINARY,
) -> Tuple[pd.DataFrame, pd.Series, pd.Series]:
    """
    Memisahkan X (fitur), y (target), dan groups (provinsi untuk GroupKFold).
    - include_socioeconomic=True  -> Experiment 1 (seluruh fitur valid)
    - include_socioeconomic=False -> Experiment 2 (tanpa indikator sosial-ekonomi)
    """
    drop_cols = list(DROP_ALWAYS)
    if not include_socioeconomic:
        drop_cols.extend(SOCIOECONOMIC_COLS)

    feature_cols = [c for c in df.columns if c not in drop_cols]
    X = df[feature_cols].copy()
    y = df[target_col].astype(int) if target_col == TARGET_BINARY else df[target_col].copy()
    groups = df[GROUP_COL].copy()
    return X, y, groups


def build_preprocessor(feature_names: List[str]) -> ColumnTransformer:
    """
    Membuat ColumnTransformer untuk scaling fitur numerik.
    Wajib di-fit HANYA pada data latih di dalam sklearn Pipeline (anti-leakage).
    """
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), feature_names),
        ],
        remainder="drop",
    )


def get_cv_splitter(strategy: str = "stratified", n_splits: int = 5):
    """
    Mengembalikan splitter cross-validation:
    - 'stratified': StratifiedKFold (menjaga proporsi 30 daerah tertinggal per fold)
    - 'group': GroupKFold berdasarkan provinsi (menguji generalisasi lintas wilayah)
    """
    if strategy == "group":
        return GroupKFold(n_splits=n_splits)
    return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=RANDOM_STATE)

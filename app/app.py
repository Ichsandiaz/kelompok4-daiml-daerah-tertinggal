"""
Skeleton Demo Prototipe Streamlit (Task 7.1 — Minggu 14-15).
Jalankan nanti dengan: streamlit run app/app.py
"""
import sys
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.preprocessing import load_raw_data, get_feature_target_split
from src.pipeline import load_pipeline
from src.explainer import jelaskan_prediksi, NAMA_FITUR

st.set_page_config(
    page_title="Prediksi Daerah Tertinggal — Kelompok 4 DAIML",
    page_icon="🗺️",
    layout="wide",
)

# CSS untuk mencegah yang terpotong & merapikan tampilan saat diprint ke PDF
st.markdown(
  """
    <style>
    /* Cegah nilai metrik terpotong (...) */
    [data-testid="stMetricValue"] {
        font-size: 1.55rem !important;
        white-space: normal !important;
        word-break: break-word !important;
        line-height: 1.25 !important;
    }
    [data-testid="stMetricLabel"] {
        white-space: normal !important;
        line-height: 1.25 !important;
    }

    /* Tampilan rapi saat Print / Save as PDF */
    @media print {
        @page {
            size: A4 portrait;
            margin: 12mm;
        }
        [data-testid="stSidebar"],
        [data-testid="stSidebarCollapsedControl"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stExpander"],
        header,
        footer {
            display: none !important;
        }
        html,
        body,
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        section.main,
        .main,
        .block-container {
            background: #ffffff !important;
            color: #111827 !important;
            max-width: 100% !important;
            padding: 0 4px !important;
            margin: 0 !important;
            border: none !important;
            box-shadow: none !important;
            overflow: visible !important;
        }
        [data-testid="stHorizontalBlock"] {
            width: 100% !important;
            max-width: 100% !important;
            gap: 0.75rem !important;
        }
        [data-testid="column"] {
            min-width: 0 !important;
        }
        [data-baseweb="select"] > div,
        [data-testid="stMetric"] {
            background: #f8fafc !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 6px !important;
            width: 100% !important;
        }
        h1, h2, h3, p, li, label, span, div, td, th {
            color: #111827 !important;
        }
        table {
            width: 100% !important;
            border-collapse: collapse !important;
            font-size: 0.80rem !important;
        }
        th, td {
            border: 1px solid #cbd5e1 !important;
            padding: 5px 7px !important;
            white-space: normal !important;
            word-break: break-word !important;
        }
        th {
            background: #e2e8f0 !important;
        }
        /* Posisi nomor 1-5 lebih proporsional & rata tengah */
        table th:first-child,
        table td:first-child {
            text-align: center !important;
            width: 28px !important;
            padding: 5px 3px !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MODEL_DISPLAY_NAMES = {
    "LogisticRegression": "Logistic Regression",
    "RandomForestClassifier": "Random Forest",
    "SVC": "SVM (RBF)",
}

@st.cache_data
def get_data():
    return load_raw_data(str(ROOT / "data" / "raw" / "master_features_v4.csv"))

@st.cache_resource
def get_models():
    pipe_exp1 = load_pipeline(ROOT / "models" / "best_pipeline_exp1.joblib")
    pipe_exp2 = load_pipeline(ROOT / "models" / "best_pipeline_exp2.joblib")
    return pipe_exp1, pipe_exp2

df = get_data()
pipe_exp1, pipe_exp2 = get_models()

st.title("Prediksi Status Daerah Tertinggal di Indonesia")
st.caption(
    "Proyek Kelompok 4 DAIML (IF24H) — Topik 17 | "
    "514 Kabupaten/Kota (Mendeley Data CC BY 4.0 & Permendes PDT No. 11/2025)"
)

with st.sidebar:
    st.header("Pengaturan Eksperimen")
    skema = st.radio(
        "Pilih Skenario Fitur",
        [
            "Experiment 1 — 29 Fitur (Dengan Sosioekonomi)",
            "Experiment 2 — 23 Fitur (Tanpa Sosioekonomi)",
        ],
    )
    use_socio = skema.startswith("Experiment 1")
    pipe = pipe_exp1 if use_socio else pipe_exp2
    model_name = type(pipe.named_steps["classifier"]).__name__

    mode = st.radio("Mode Demo", ["Pilih Wilayah (Data Nyata)", "Simulasi What-If"])
    st.divider()
    st.info(
        "Hasil prediksi merupakan alat bantu analisis indikator wilayah, "
        "bukan penetapan resmi pemerintah."
    )

X_all, _, _ = get_feature_target_split(df, include_socioeconomic=use_socio)
feature_names = list(X_all.columns)
X_ref = X_all[df["is_tertinggal"] == False]

if mode == "Pilih Wilayah (Data Nyata)":
    col_prov, col_kab = st.columns(2)
    with col_prov:
        prov_list = sorted(df["prov_name"].unique())
        selected_prov = st.selectbox("Pilih Provinsi", prov_list)
    with col_kab:
        kab_list = sorted(df[df["prov_name"] == selected_prov]["kabkota_name"].unique())
        selected_kab = st.selectbox("Pilih Kabupaten/Kota", kab_list)

    idx = df[(df["prov_name"] == selected_prov) & (df["kabkota_name"] == selected_kab)].index[0]
    X_row = X_all.loc[[idx]]
    status_asli = df.loc[idx, "tertinggal_status"]
    kab_label = selected_kab
    prov_label = selected_prov
else:
    st.subheader("Simulasi What-If Indikator Daerah")
    base_idx = st.selectbox(
        "Ambil nilai awal dari Kabupaten/Kota:",
        df.index,
        format_func=lambda i: f"{df.loc[i, 'kabkota_name']} ({df.loc[i, 'prov_name']})",
    )
    X_row = X_all.loc[[base_idx]].copy()
    status_asli = df.loc[base_idx, "tertinggal_status"]
    kab_label = f"Simulasi ({df.loc[base_idx, 'kabkota_name']})"
    prov_label = df.loc[base_idx, "prov_name"]

    sim_cols = [c for c in [
        "ipm_2024", 
        "ppm_2024", 
        "ntl_radiance_mean",
        "road_density_km_per_km2", 
        "dist_to_primary_trunk_km", 
        "elevation_mean_m"
    ] if c in feature_names]

    c1, c2, c3 = st.columns(3)
    for i, col in enumerate(sim_cols):
        target_col = [c1, c2, c3][i % 3]
        min_v = float(X_all[col].min())
        max_v = float(X_all[col].max())
        cur_v = float(X_row[col].iloc[0])
        X_row.loc[X_row.index[0], col] = target_col.slider(
            NAMA_FITUR.get(col, col), min_value=min_v, max_value=max_v, value=cur_v
        )

hasil = jelaskan_prediksi(
    pipe=pipe,
    X_row=X_row,
    X_ref=X_ref,
    feature_names=feature_names,
    kabkota=kab_label,
    prov=prov_label,
    model_name=model_name,
    skema_fitur="29 Fitur" if use_socio else "23 Fitur",
    top_k=5,
)

st.caption(
    f"**Skenario aktif:** {'Experiment 1 (29 Fitur + Sosioekonomi)' if use_socio else 'Experiment 2 (23 Fitur Non-Sosioekonomi)'} "
    f"| **Mode:** {mode} | **Wilayah:** {kab_label} ({prov_label})"
)

st.divider()
m1, m2, m3, m4 = st.columns(4)
m1.metric("Prediksi Model", hasil["label"])
m2.metric("Probabilitas Tertinggal", f"{hasil['probabilitas'] * 100:.1f}%")
m3.metric("Status Resmi (Permendes 11/2025)", status_asli)
m4.metric("Algoritma Aktif", model_name)

st.write("")
col_left, col_right = st.columns([1.25, 1])
with col_left:
    st.subheader("5 Indikator Pendorong Utama")
    drivers_show = hasil["drivers"][
      ["label", "nilai_wilayah", "median_tidak_tertinggal", "z_score", "arah"]
      ].copy()
    drivers_show.columns = [
      "Indikator", 
      "Nilai Wilayah", 
      "Median Non-Tertinggal", 
      "Z-Score", 
      "Arah"]
    for c in ["Nilai Wilayah", "Median Non-Tertinggal", "Z-Score"]:
        drivers_show[c] = drivers_show[c].map(lambda x: f"{x:.2f}")
        drivers_show.index = range(1, len(drivers_show) + 1)
        drivers_show.index.name = "No"
    st.table(drivers_show)

with col_right:
    st.subheader("Ringkasan Interpretasi Kebijakan")
    st.markdown(hasil["penjelasan"])
    with st.expander("Lihat Prompt Terstruktur (prompts/policy_explainer.txt)"):
        st.code(hasil["prompt"], language="text")

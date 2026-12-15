"""
Helper untuk menjelaskan hasil prediksi status daerah tertinggal
menggunakan permutation importance dan template prompt di prompts/policy_explainer.txt.
"""

from pathlib import Path
import numpy as np
import pandas as pd

PROMPT_FILE = Path(__file__).resolve().parent.parent / "prompts" / "policy_explainer.txt"

NAMA_FITUR = {
    "ipm_2023": "IPM 2023",
    "ipm_2024": "IPM 2024",
    "ppm_2023": "Kemiskinan 2023 (%)",
    "ppm_2024": "Kemiskinan 2024 (%)",
    "population_2023": "Penduduk 2023",
    "population_2024": "Penduduk 2024",
    "ntl_radiance_mean": "Cahaya Malam VIIRS",
    "elevation_mean_m": "Ketinggian Rata-rata (m)",
    "elevation_std_m": "Variasi Ketinggian (m)",
    "pct_tree_cover": "Tutupan Hutan (%)",
    "pct_shrubland": "Semak Belukar (%)",
    "pct_grassland": "Padang Rumput (%)",
    "pct_cropland": "Lahan Pertanian (%)",
    "pct_built_up": "Lahan Terbangun (%)",
    "pct_bare_sparse_veg": "Lahan Terbuka (%)",
    "pct_snow_ice": "Salju/Es (%)",
    "pct_water": "Perairan (%)",
    "pct_wetland": "Lahan Basah (%)",
    "pct_mangroves": "Mangrove (%)",
    "allsky_sfc_sw_dwn_mean": "Radiasi Matahari",
    "t2m_mean": "Suhu Udara 2m (C)",
    "ws10m_mean": "Angin 10m (m/s)",
    "ws50m_mean": "Angin 50m (m/s)",
    "rh2m_mean": "Kelembapan 2m (%)",
    "prectotcorr_mean": "Curah Hujan (mm/hari)",
    "wind_speed_100m_mean_ms": "Angin 100m (m/s)",
    "road_length_km": "Panjang Jalan (km)",
    "road_density_km_per_km2": "Kepadatan Jalan (km/km2)",
    "dist_to_primary_trunk_km": "Jarak ke Jalan Primer (km)",
}


def ambil_fitur_pendorong(pipe, X_row, X_ref, feature_names, perm_importance=None, top_k=5):
    """
    Ambil top-k fitur pendorong untuk satu kabupaten/kota.
    Jika perm_importance disediakan (hasil sklearn permutation_importance),
    bobot fitur memakai permutation importance * |z_score|.
    """
    scaler = pipe.named_steps["preprocessor"].named_transformers_["num"]
    clf = pipe.named_steps["classifier"]

    nilai = X_row[feature_names].iloc[0].to_numpy(dtype=float)
    z_score = scaler.transform(X_row[feature_names])[0]
    median_ref = X_ref[feature_names].median().to_numpy(dtype=float)

    if perm_importance is not None:
        bobot = np.array([max(float(perm_importance.get(f, 0.0)), 0.0) for f in feature_names])
        skor = bobot * np.abs(z_score)
        if np.all(skor == 0):
            skor = np.abs(z_score)
        arah = np.where(nilai >= median_ref, "di atas median", "di bawah median")
    elif hasattr(clf, "coef_"):
        kontribusi = clf.coef_[0] * z_score
        skor = np.abs(kontribusi)
        arah = np.where(kontribusi >= 0, "mendorong Tertinggal", "mendorong Tidak Tertinggal")
    elif hasattr(clf, "feature_importances_"):
        skor = clf.feature_importances_ * np.abs(z_score)
        arah = np.where(nilai >= median_ref, "di atas median", "di bawah median")
    else:
        skor = np.abs(z_score)
        arah = np.where(nilai >= median_ref, "di atas median", "di bawah median")

    hasil = pd.DataFrame({
        "fitur": feature_names,
        "label": [NAMA_FITUR.get(f, f) for f in feature_names],
        "nilai_wilayah": nilai,
        "median_tidak_tertinggal": median_ref,
        "z_score": z_score,
        "skor": skor,
        "arah": arah,
    })
    return hasil.sort_values("skor", ascending=False).head(top_k).reset_index(drop=True)


def buat_prompt_penjelas(kabkota, prov, model_name, skema_fitur, label_pred, prob, drivers_df):
    """Isi template di prompts/policy_explainer.txt dengan data hasil prediksi."""
    template = PROMPT_FILE.read_text(encoding="utf-8")
    baris = []
    for i, r in drivers_df.iterrows():
        baris.append(
            f"{i + 1}. {r['label']} ({r['fitur']}): {r['nilai_wilayah']:.2f} "
            f"(median Tidak Tertinggal = {r['median_tidak_tertinggal']:.2f}, "
            f"z = {r['z_score']:+.2f}, {r['arah']})"
        )
    return template.format(
        kabkota_name=kabkota,
        prov_name=prov,
        model_name=model_name,
        feature_scheme=skema_fitur,
        predicted_label=label_pred,
        prob_pct=prob * 100,
        top_k=len(drivers_df),
        drivers_text="\n".join(baris),
    )


def ringkasan_penjelas_lokal(kabkota, prov, model_name, skema_fitur, label_pred, prob, drivers_df):
    """Ringkasan narasi lokal (tanpa API key) agar notebook selalu jalan offline."""
    top3 = "; ".join(
        f"{r['label']} = {r['nilai_wilayah']:.2f} (median non-tertinggal {r['median_tidak_tertinggal']:.2f})"
        for _, r in drivers_df.head(3).iterrows()
    )

    fitur_utama = set(drivers_df["fitur"])
    saran = []
    if fitur_utama & {"ppm_2023", "ppm_2024", "ipm_2023", "ipm_2024"}:
        saran.append("pengentasan kemiskinan dan peningkatan layanan pendidikan/kesehatan (IPM)")
    if fitur_utama & {"road_density_km_per_km2", "road_length_km", "dist_to_primary_trunk_km"}:
        saran.append("perbaikan akses dan konektivitas jaringan jalan primer")
    if fitur_utama & {"ntl_radiance_mean", "pct_built_up"}:
        saran.append("perluasan elektrifikasi dan penguatan pusat ekonomi lokal")
    if not saran:
        saran.append("penguatan infrastruktur dasar sesuai karakter geografis daerah")

    return (
        f"- Prediksi : {kabkota} ({prov}) -> {label_pred} (probabilitas {prob * 100:.1f}%, {model_name} - {skema_fitur}).\n"
        f"- Indikator menonjol (berbasis permutation importance) : {top3}.\n"
        f"- Prioritas perhatian : {', '.join(saran)}.\n"
        f"- Catatan : hasil model hanya alat bantu interpretasi, bukan penetapan resmi status daerah tertinggal."
    )


def jelaskan_prediksi(
    pipe, X_row, X_ref, feature_names, kabkota, prov, model_name, skema_fitur,
    perm_importance=None, top_k=5
):
    """Menghasilkan driver fitur, prompt LLM, dan ringkasan penjelasan."""
    prob = float(pipe.predict_proba(X_row[feature_names])[0, 1])
    pred = int(pipe.predict(X_row[feature_names])[0])
    label_pred = "Tertinggal" if pred == 1 else "Tidak Tertinggal"

    drivers = ambil_fitur_pendorong(
        pipe, X_row, X_ref, feature_names, perm_importance=perm_importance, top_k=top_k
    )
    prompt = buat_prompt_penjelas(kabkota, prov, model_name, skema_fitur, label_pred, prob, drivers)
    penjelasan = ringkasan_penjelas_lokal(kabkota, prov, model_name, skema_fitur, label_pred, prob, drivers)

    return {
        "prediksi": pred,
        "label": label_pred,
        "probabilitas": prob,
        "drivers": drivers,
        "prompt": prompt,
        "penjelasan": penjelasan,
    }

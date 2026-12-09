# Audit & Panduan Dataset (Task 1.3)

- **Nama File Utama:** `master_features_v4.csv` (217 KB) & `data_dictionary.csv` (6.29 KB)
- **Tanggal Unduh & Audit:** 9 Desember 2026
- **Sumber:** [Mendeley Data — District-Level Geospatial and Socioeconomic Dataset](https://data.mendeley.com/datasets/xxx26vkpsb/1)
- **Lisensi:** CC BY 4.0
- **Cakupan & Ukuran:** 514 baris (seluruh kabupaten/kota di Indonesia pada 38 provinsi), 45 kolom, 0 *missing values*, 0 baris duplikat.
- **Label Target:** Mengacu pada Permendes PDT No. 11/2025:
  - `is_tertinggal` (biner): `True` = 30 kabupaten/kota (5,84%), `False` = 484 kabupaten/kota (94,16%).
  - `tertinggal_status` (3 kelas): `Tidak Tertinggal` (484), `Tertinggal` (18), `Sangat Tertinggal` (12).

## Cara Menyiapkan Data Secara Lokal
1. Unduh file dari Mendeley Data atau salin dari Google Drive kelompok (`Kelompok4_DAIML_DaerahTertinggal/01_Data_Mentah/`).
2. Letakkan `master_features_v4.csv` dan `data_dictionary.csv` di dalam folder `data/raw/`.
3. Pastikan `data/raw/` masuk ke `.gitignore` jika tidak ingin mengunggah file data mentah ke GitHub.

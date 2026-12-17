# Prediksi Status Daerah Tertinggal di Indonesia (Kelompok 4 — Topik 17)

Proyek kelompok mata kuliah **Data Analytics and Machine Learning (DAIML / IF52510031)**, Program Studi Informatika, Universitas Al-Azhar Indonesia (Kelas IF24H).

## Anggota & Peran

| Peran                               | Kode     | Nama                           |
| :---------------------------------- | :------- | :----------------------------- |
| Project Lead                        | PL       | Luthfiyah Azzahra H            |
| Documentation & Media Lead          | DOC      | Tasyah Febriani                |
| Data Engineer & Operations          | DE + OPS | Muhammad Ichsan Diaz Permadi   |
| Machine Learning Engineer           | MLE      | Salma Ayu Fazila Prasetyo      |
| Responsible AI & Evaluation Analyst | RAI      | Nabila Tamara Octavia Rahmawan |

## Sumber Data

- **Nama Dataset:** District-Level Geospatial and Socioeconomic Dataset for Renewable-Energy Access Prioritization Across Indonesia's 514 Regencies (`master_features_v4.csv`)
- **Sumber:** [Mendeley Data](https://data.mendeley.com/datasets/xxx26vkpsb/1)
- **Ukuran:** 514 kabupaten/kota × 45 kolom (0 missing values)
- **Lisensi:** CC BY 4.0

## Cara Menjalankan (Lokal / VS Code)

1. Pastikan Python **3.10+** terpasang.
2. Buat virtual environment dan instal dependensi:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   # source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Unduh `master_features_v4.csv` dan `data_dictionary.csv` dari Mendeley Data (atau folder `01_Data_Mentah` di Google Drive kelompok) lalu simpan ke folder `data/raw/` (folder ini tidak di-commit ke Git).
4. Jalankan notebook `notebooks/01_eda.ipynb` dari atas ke bawah (_Restart & Run All_).

## Struktur Repositori

```text
kelompok4-daiml-daerah-tertinggal/
├── README.md
├── requirements.txt
├── ai_log.csv
├── data/
│   ├── README.md
│   ├── data_card.md
│   └── processed/
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_modeling.ipynb
│   └── 03_responsible_ai.ipynb
├── src/
│   ├── preprocessing.py
│   ├── pipeline.py
│   ├── train.py
│   └── evaluate.py
├── models/
├── prompts/
├── reports/figures/
└── app/
    └── app.py
```

## Cara Menjalankan Pipeline & Demo (Python 3.10)

1. Aktifkan virtual environment dan instal dependensi:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Letakkan `master_features_v4.csv` dan `data_dictionary.csv` di `data/raw/`.
3. Latih ulang kedua model pipeline (`random_state=42`) dan simpan ke `models/*.joblib`:
   ```bash
   python -m src.train
   ```
4. Jalankan evaluasi Test Split & `GroupKFold` lintas provinsi:
   ```bash
   python -m src.evaluate
   ```
5. Jalankan aplikasi demo interaktif Streamlit:
   ```bash
   streamlit run app/app.py
   ```

## Tautan Luaran Diseminasi (Diisi di Minggu 15)

- **Video Explainer:** [Akan ditambahkan]
- **Poster/Infografis:** [Akan ditambahkan]

## Pernyataan Penggunaan AI

[Akan difinalisasi di Minggu 15 sesuai catatan lengkap di `ai_log.csv`.]

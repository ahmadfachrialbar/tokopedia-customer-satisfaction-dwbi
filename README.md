# Tokopedia Customer Satisfaction Analytics & Negative Review Prediction

Tugas Besar **BBK3BAB3 – Data Warehouse dan Business Intelligence (2026)**  
Kelompok 1 – Kelas 07 Reg 02

## Ringkasan Proyek

Sistem analitik *end-to-end* berbasis Data Warehouse dan Business Intelligence untuk mengevaluasi kepuasan pelanggan pada dataset ulasan produk Tokopedia tahun 2019 (`40.607` ulasan, `3.664` produk, `158` toko, `5` kategori) menggunakan perspektif **Balanced Scorecard – Customer**.

- **Business Objective:** Menganalisis dan meningkatkan kepuasan pelanggan berdasarkan rating dan ulasan produk Tokopedia melalui pengukuran 8 KPI, identifikasi kategori serta produk bermasalah, dan prediksi potensi ulasan negatif menggunakan *machine learning*.
- **Repository:** https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git

---

## Peta Lokasi File Penting

| Komponen | Lokasi File / Folder |
|---|---|
| **Dataset Utama & Referensi** | `data/raw/tokopedia-product-reviews-2019.csv`, `data/reference/category_mapping.csv` |
| **EDA & Audit Data** | `notebooks/01_eda.ipynb`, `docs/data_dictionary.md`, `docs/eda_summary.md`, `docs/eda_findings.md`, `docs/images/` |
| **BSC & Definisi KPI** | `docs/kpi_definition.md` |
| **Star Schema & MySQL DDL** | `docs/star_schema.md`, `docs/diagrams/star_schema.mmd`, `database/01_create_database.sql` s.d. `database/07_validation.sql` |
| **ETL (Pentaho PDI)** | `etl/jobs/run_tokopedia_dw.kjb`, `etl/transformations/01_extract_staging.ktr` s.d. `07_data_quality_check.ktr`, `etl/README.md`, `src/etl_builder.py` |
| **Data Mining & Prediksi** | `notebooks/02_modeling.ipynb`, `notebooks/03_model_evaluation.ipynb`, `src/preprocessing/text_cleaner.py`, `src/modeling/predict_to_mysql.py`, `models/artifacts/`, `models/metrics/` |
| **Perancangan & File Dashboard Tableau** | `tableau/workbook/tokopedia_customer_satisfaction.twb`, `tableau/exports/`, `tableau/tableau_dashboard_specification.md`, `tableau/calculated_fields.md`, `tableau/tableau_kpi_mapping.xlsx`, `tableau/STEP_BY_STEP_TABLEAU_GUIDE.md` |
| **Laporan & Demo** | `report/academic_report.md`, `report/academic_report.docx`, `report/academic_report.pdf`, `docs/final_demo_script.md`, `docs/final_testing_report.md`, `docs/ai-evidence/README.md` |

---

## Panduan Setup Setelah `git clone`

### 1. Clone Repository
```bash
git clone https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git
cd tokopedia-customer-satisfaction-dwbi
```

### 2. Siapkan Environment Python
Gunakan Python 3.10+ (proyek diuji pada Python 3.12.3):
```bash
pip install pandas numpy matplotlib seaborn scikit-learn sqlalchemy pymysql mysql-connector-python openpyxl joblib nbformat nbconvert ipykernel
```

### 3. Penyesuaian Port MySQL (`3307` vs `3306`)
Konfigurasi default proyek ini disetel ke **Laragon MySQL port `3307`** (`host: 127.0.0.1`, `user: root`, `password: ""`).  
Jika MySQL/MariaDB lokal Anda menggunakan port default **`3306`** (atau host/password berbeda):

- **Cara Cepat (Environment Variables — direkomendasikan untuk Python):**
  ```powershell
  $env:DB_HOST="127.0.0.1"
  $env:DB_PORT="3306"
  $env:DB_USER="root"
  $env:DB_PASSWORD=""
  $env:DB_NAME="tokopedia_dw"
  ```
- **Untuk Pentaho PDI (`Kitchen.bat` / `Pan.bat`):**
  Tambahkan parameter `-param:DB_PORT=3306` saat menjalankan job, atau ubah `DEFAULT_PORT` di `src/etl_builder.py` lalu jalankan `python src/etl_builder.py`.

### 4. Buat Schema & Jalankan ETL Pentaho
1. Nyalakan MySQL/Laragon, lalu jalankan DDL secara berurutan (sesuaikan `-P 3307` atau `-P 3306`):
   ```powershell
   Get-Content database/01_create_database.sql | mysql -h 127.0.0.1 -P 3307 -u root
   Get-Content database/02_create_dimensions.sql | mysql -h 127.0.0.1 -P 3307 -u root
   Get-Content database/03_create_fact.sql | mysql -h 127.0.0.1 -P 3307 -u root
   Get-Content database/04_seed_dimensions.sql | mysql -h 127.0.0.1 -P 3307 -u root
   Get-Content database/05_create_prediction_table.sql | mysql -h 127.0.0.1 -P 3307 -u root
   Get-Content database/06_kpi_views.sql | mysql -h 127.0.0.1 -P 3307 -u root
   ```
2. Jalankan job Pentaho PDI (sesuaikan path `Kitchen.bat` dan `-param:DB_PORT` jika perlu):
   ```powershell
   & "D:\pentaho\data-integration\Kitchen.bat" -file="etl\jobs\run_tokopedia_dw.kjb" -param:DB_PORT=3307 -level=Basic
   ```

### 5. Jalankan Data Mining & Integrasi Prediksi ke MySQL
```powershell
python src/modeling/predict_to_mysql.py
```
Untuk melatih ulang model dari awal, jalankan `notebooks/02_modeling.ipynb` lalu `notebooks/03_model_evaluation.ipynb`.

### 6. Buka / Lanjutkan Dashboard Tableau
1. Buka `tableau/workbook/tokopedia_customer_satisfaction.twb` di **Tableau Desktop**.
2. Ikuti panduan lengkap pada `tableau/STEP_BY_STEP_TABLEAU_GUIDE.md` untuk merapikan visualisasi, menyimpan `.twbx`, mengambil 4 screenshot PNG, dan mempublikasikan ke **Tableau Public**.

---

## Preview Dashboard Tableau

### 1. Executive Overview
![Executive Overview](tableau/screenshots/01_executive_overview.png)

### 2. Category Performance
![Category Performance](tableau/screenshots/02_category_performance.png)

### 3. Product & Shop Analysis
![Product & Shop Analysis](tableau/screenshots/03_product_shop_analysis.png)

### 4. Predictive Insights
![Predictive Insights](tableau/screenshots/04_predictive_insights.png)

---

## Indeks Dokumentasi

- [Progress Tracker Proyek](docs/project_progress.md)
- [Dokumentasi Environment](docs/environment.md)
- [Checklist Implementasi](docs/implementation_checklist.md)
- [Laporan Pengujian Akhir](docs/final_testing_report.md)
- [Naskah Demo](docs/final_demo_script.md)
- [Product Requirements Document](prd.md)

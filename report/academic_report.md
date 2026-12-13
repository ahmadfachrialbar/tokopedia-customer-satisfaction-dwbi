# LAPORAN TUGAS BESAR
## BBK3BAB3 – Data Warehouse dan Business Intelligence (2026)

### Tokopedia Customer Satisfaction Analytics & Negative Review Prediction

---

## 1. Sampul & Identitas Proyek
- **Judul Proyek:** Tokopedia Customer Satisfaction Analytics & Negative Review Prediction
- **Mata Kuliah:** BBK3BAB3 – Data Warehouse dan Business Intelligence
- **Kelas / Kelompok:** Kelas 07 Reg 02 – Kelompok 1
- **Anggota Tim:**
  - Anggota 1 (Business Analyst): `[PLACEHOLDER: Nama Lengkap - NIM]`
  - Anggota 2 (Data Engineer): `[PLACEHOLDER: Nama Lengkap - NIM]`
  - Anggota 3 (ETL & Data Scientist): `[PLACEHOLDER: Nama Lengkap - NIM]`
  - Anggota 4 (BI Developer): `[PLACEHOLDER: Nama Lengkap - NIM]`
- **Repository GitHub:** https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git
- **Tautan Dashboard Online:** `[PLACEHOLDER: URL Tableau Public setelah publikasi]`

---

## 2. Ringkasan (Abstract)
Proyek ini membangun sistem analitik *end-to-end* berbasis Data Warehouse, Extract-Transform-Load (ETL), Data Mining, dan Business Intelligence untuk mengevaluasi kepuasan pelanggan pada dataset ulasan produk Tokopedia tahun 2019 (`40.607` ulasan, `3.664` produk, `158` toko, `5` kategori). Data diproses menggunakan **Pentaho Data Integration (Kettle 10.2)** ke dalam **Star Schema** pada **MySQL 8.0.30** (`tokopedia_dw`). Evaluasi delapan KPI pada perspektif *Customer* menunjukkan rata-rata rating keseluruhan `4,6426` (`ACHIEVED`), namun kategori `handphone` hanya mencapai `4,3784` dengan tingkat ulasan negatif `6,93%` (`NOT ACHIEVED`). Model klasifikasi *Logistic Regression* dengan TF-IDF berhasil mencapai **PR-AUC `0,4839`** dan **Recall kelas negatif `78,92%`** pada *test set* (`n = 8.122`), lalu mengintegrasikan skor prediksi ke tabel `fact_review_prediction` untuk mendukung prioritas audit kualitas ulasan di Tableau.

---

## 3. Pendahuluan (Introduction)
Pertumbuhan transaksi *e-commerce* menjadikan ulasan pelanggan sebagai sinyal penting untuk memantau kualitas produk dan pengalaman belanja. Namun, ribuan ulasan tidak terstruktur sulit dievaluasi secara manual. Oleh karena itu, diperlukan gudang data (*data warehouse*) yang konsisten untuk mengukur *Key Performance Indicators* (KPI) kepuasan pelanggan serta model klasifikasi otomatis untuk mendeteksi ulasan berpotensi negatif.

---

## 4. Tujuan Proyek (Project Objectives)
1. Merumuskan *objective* dan minimal lima KPI berbasis *Balanced Scorecard (Customer Perspective)*.
2. Melakukan audit kualitas data dan *Exploratory Data Analysis* (EDA) pada dataset ulasan Tokopedia 2019.
3. Merancang dan mengimplementasikan *Star Schema* pada MySQL (`tokopedia_dw`).
4. Membangun alur ETL *idempotent* menggunakan Pentaho Data Integration.
5. Mengembangkan model klasifikasi ulasan negatif dan menyimpan hasil prediksi secara terpisah di MySQL.
6. Menyajikan hasil KPI dan *predictive insights* dalam empat *dashboard* interaktif Tableau.

---

## 5. Pemahaman Bisnis & Balanced Scorecard (BSC)
- **Perspektif BSC:** *Customer Perspective* — dipilih karena dataset menyediakan skor rating (1–5) dan teks ulasan pelanggan yang merepresentasikan kepuasan langsung terhadap produk.
- **Business Objective:** Menganalisis dan meningkatkan kepuasan pelanggan berdasarkan rating dan ulasan produk Tokopedia melalui pengukuran KPI, identifikasi kategori serta produk bermasalah, dan prediksi potensi ulasan negatif.

---

## 6. Key Performance Indicators (KPI)
Target awal di bawah ini merupakan **target akademik proyek** (bukan standar resmi Tokopedia). Seluruh nilai aktual tervalidasi identik antara EDA (`notebooks/01_eda.ipynb`) dan query SQL (`vw_kpi_summary`):

| KPI ID | Nama KPI | Rumus | Target | Aktual | Status |
|---|---|---|---|---|---|
| KPI-01 | Average Customer Rating | `AVG(rating)` | `>= 4,50` | `4,6426` | `ACHIEVED` |
| KPI-02 | Positive Review Rate | `Rating 4–5 / Total * 100%` | `>= 90,00%` | `93,23%` | `ACHIEVED` |
| KPI-03 | Negative Review Rate | `Rating 1–2 / Total * 100%` | `<= 3,00%` | `2,28%` | `ACHIEVED` |
| KPI-04 | Low Rating Rate | `Rating 1–3 / Total * 100%` | `<= 8,00%` | `6,77%` | `ACHIEVED` |
| KPI-05 | Total Review | `COUNT(review)` | `40.607` (Baseline) | `40.607` | `ACHIEVED` |
| KPI-06 | Average Rating per Category | `AVG(rating)` per kategori | `>= 4,50` semua kategori | `4,3784` (`handphone`) | `NOT ACHIEVED` |
| KPI-07 | Products with Negative Reviews Rate | `Produk rating 1–2 / Total produk * 100%` | `<= 15,00%` | `12,36%` (`453/3.664`) | `ACHIEVED` |
| KPI-08 | Review Text Completeness | `Review non-kosong / Total * 100%` | `>= 98,00%` | `100,00%` | `ACHIEVED` |

---

## 7. Deskripsi Sumber Data & Exploratory Data Analysis (EDA)
- **Sumber Utama:** `tokopedia-product-reviews-2019.csv` (`40.607` baris, `8` kolom: `text`, `rating`, `category`, `product_name`, `product_id`, `sold`, `shop_id`, `product_url`).
- **Data Pendukung:** `data/reference/category_mapping.csv` (pemetaan internal 5 kategori sumber ke `standard_category` dan `category_group`).
- **Temuan Kualitas Data:**
  - `0` baris duplikat penuh maupun duplikat `(product_id, shop_id, rating, text)`.
  - `0` konflik atribut pada `product_id` (3.664 produk konsisten).
  - `14` nilai kosong pada `sold`, serta format string seperti `'2,9rb'` dan `'broken'`.
  - `682` ulasan (`1,68%`) mengandung *HTML entities* (`&amp;`, `&quot;`, dll.).
  - Panjang teks ulasan: min `5`, median `43`, rata-rata `55,37`, maks `1.274` karakter.
  - Ketidakseimbangan kelas target: `925` ulasan negatif (rating 1–2, `2,28%`) vs `39.682` non-negatif (`97,72%`), rasio `42,90 : 1`.

---

## 8. Arsitektur Data Warehouse & Desain Star Schema
- **RDBMS:** MySQL `8.0.30` (Laragon lokal, port `3307`, database `tokopedia_dw`, charset `utf8mb4_unicode_ci`).
- **Grain `fact_review`:** Satu baris mewakili satu ulasan produk yang valid (`40.607` baris).
- **Tabel Dimensi:** `dim_shop` (`158` baris), `dim_category` (`5` baris), `dim_rating` (`5` baris), `dim_product` (`3.664` baris, menyimpan `sold_count_snapshot` agar tidak dijumlahkan pada level ulasan).
- **Tabel Tambahan:** `staging_tokopedia_reviews`, `fact_review_prediction`, `etl_batch_log`, `etl_reject_log`.

---

## 9. Implementasi ETL (Pentaho Data Integration)
Pipeline ETL dibangun menggunakan **Pentaho PDI (Kettle 10.2)** melalui job `etl/jobs/run_tokopedia_dw.kjb` yang mengorkestrasi 7 transformasi (`01_extract_staging.ktr` hingga `07_data_quality_check.ktr`):
1. Ekstraksi CSV ulasan (`newline_possible=Y` untuk menangani `2.176` ulasan multi-baris) dan `category_mapping.csv`.
2. Pembersihan spasi, validasi rating (`1–5`), konversi `sold` (`'2,9rb'` -> `2900`, `'broken'` -> `NULL`), dan *HTML decoding*.
3. Pembuatan `source_review_id` deterministik (SHA-256) dan pemuatan *idempotent* (`Insert / Update`).
4. Pengujian ulang (*rerun*) membuktikan `0` duplikasi, `0` *orphan foreign key*, dan status `SUCCESS` pada `etl_batch_log`.

---

## 10. Analisis KPI SQL
Seluruh view KPI didefinisikan pada `database/06_kpi_views.sql` (`vw_kpi_summary`, `vw_kpi_by_category`, `vw_kpi_by_product`, `vw_kpi_by_shop`, `vw_tableau_reviews`).

| Kategori | Total Review | Produk Unik | Avg Rating | Positive Rate | Negative Rate | Status |
|---|---:|---:|---:|---:|---:|---|
| `elektronik` | 15.897 | 821 | 4,7575 | 96,28% | 1,18% | `ACHIEVED` |
| `fashion` | 8.910 | 1.520 | 4,6745 | 93,64% | 2,17% | `ACHIEVED` |
| `olahraga` | 7.838 | 542 | 4,5797 | 92,66% | 1,21% | `ACHIEVED` |
| `handphone` | 6.136 | 721 | 4,3784 | 85,07% | 6,93% | `NOT ACHIEVED` |
| `pertukangan` | 1.826 | 60 | 4,6435 | 94,52% | 1,31% | `ACHIEVED` |

---

## 11. Metodologi Data Mining, Evaluasi, & Integrasi Prediksi
- **Target & Fitur:** `negative_review_flag` (`1` = rating 1–2, `0` = rating 3–5). Fitur: `review_text` (TF-IDF unigram+bigram) dan `category_name` (One-Hot Encoding). Kolom `rating` dilarang keras sebagai fitur.
- **Pembagian Data:** *Stratified split* `80%` latih (`32.485`) / `20%` uji (`8.122`), `random_state=42`, menggunakan `Pipeline` untuk mencegah *data leakage*.

| Model | Accuracy | Precision (Neg) | Recall (Neg) | F1 (Neg) | Macro F1 | PR-AUC | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| `DummyClassifier (most_frequent)` | 0,9772 | 0,0000 | 0,0000 | 0,0000 | 0,4942 | 0,0228 | 0,5000 |
| `LogisticRegression (balanced, text+cat)` | 0,9559 | 0,3140 | **0,7892** | 0,4492 | 0,7131 | **0,4839** | **0,9544** |
| `LogisticRegression (balanced, +prod_name)` | 0,9588 | 0,3188 | 0,7135 | 0,4407 | 0,7097 | 0,4761 | 0,9489 |
| `LinearSVC (balanced, text+cat)` | 0,9729 | **0,4314** | 0,5946 | **0,5000** | **0,7430** | 0,4622 | 0,9444 |

- **Model Terpilih:** `LogisticRegression (balanced, text+cat)` (`logreg_tfidf_cat_v1`), *Confusion Matrix* test set: `TN = 7.618`, `FP = 319`, `FN = 39`, `TP = 146`. Uji generalisasi produk tak terlihat (*GroupShuffleSplit* pada `product_id`, `n = 9.057`) menghasilkan Recall `85,57%` dan PR-AUC `0,5603`.
- **Integrasi ke MySQL:** `src/modeling/predict_to_mysql.py` memuat `40.607` baris prediksi ke `fact_review_prediction` (`2.208` ulasan ditandai berpotensi negatif / `5,44%`, akurasi keseluruhan `96,57%`, `0` *orphan FK*).

---

## 12. Perancangan Dashboard KPI (Tableau)
Spesifikasi lengkap tersedia di `tableau/tableau_dashboard_specification.md` dan `tableau/calculated_fields.md` untuk empat halaman dashboard:
1. **Executive Overview** — `[PLACEHOLDER: Screenshot 01_executive_overview.png]`
2. **Category Performance** — `[PLACEHOLDER: Screenshot 02_category_performance.png]`
3. **Product & Shop Analysis** — `[PLACEHOLDER: Screenshot 03_product_shop_analysis.png]`
4. **Predictive Insights** — `[PLACEHOLDER: Screenshot 04_predictive_insights.png]`

---

## 13. Insight Bisnis, Kesimpulan, & Keterbatasan
- **Insight Utama:** Fokus perbaikan kualitas dan verifikasi penjual pada kategori `handphone` (`6,93%` ulasan negatif); gunakan skor probabilitas model `logreg_tfidf_cat_v1` sebagai antrean prioritas tim QA; terapkan batas minimum ulasan (`>= 10`) saat mengevaluasi produk bermasalah.
- **Keterbatasan:** Dataset tidak menyediakan tanggal ulasan, ID pelanggan, harga, maupun nilai transaksi, sehingga analisis tren waktu, *churn*, dan omzet tidak dilakukan.

---

## 14. Pembagian Tugas Anggota Tim
| Anggota | Peran | Tanggung Jawab |
|---|---|---|
| `[PLACEHOLDER: Nama Anggota 1 - NIM]` | Business Analyst | Objective, BSC, definisi KPI, analisis bisnis |
| `[PLACEHOLDER: Nama Anggota 2 - NIM]` | Data Engineer | EDA, Star Schema, MySQL DDL, validasi data |
| `[PLACEHOLDER: Nama Anggota 3 - NIM]` | ETL & Data Scientist | Pentaho ETL, preprocessing, klasifikasi, integrasi prediksi |
| `[PLACEHOLDER: Nama Anggota 4 - NIM]` | BI Developer | Tableau dashboard, calculated fields, publikasi online |

---

## 15. Referensi & Lampiran Bukti Penggunaan AI
1. farhamu (2019). *Tokopedia Product Reviews 2019*. Hugging Face Datasets. https://huggingface.co/datasets/farhamu/tokopedia-product-reviews-2019
2. Instruksi Tugas Besar BBK3BAB3 – Data Warehouse dan Business Intelligence 2026.
3. Dokumentasi bukti penggunaan AI: lihat `docs/ai-evidence/README.md` (`[PLACEHOLDER: Link/ekspor HTML percakapan AI]`).

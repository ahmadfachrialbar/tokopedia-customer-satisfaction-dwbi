# PRODUCT REQUIREMENTS DOCUMENT (PRD)

# TOKOPEDIA CUSTOMER SATISFACTION ANALYTICS & NEGATIVE REVIEW PREDICTION

**Tugas Besar BBK3BAB3 – Data Warehouse dan Business Intelligence 2026**

| Informasi | Detail |
|---|---|
| Nama Proyek | Tokopedia Customer Satisfaction Analytics & Negative Review Prediction |
| Mata Kuliah | BBK3BAB3 – Data Warehouse dan Business Intelligence |
| Domain | Retail & E-commerce |
| Balanced Scorecard | Customer Perspective |
| Dataset Utama | Tokopedia Product Reviews 2019 |
| Database | MySQL |
| Data Warehouse Architecture | Star Schema |
| ETL Tool | Pentaho Data Integration (PDI) |
| Data Mining | Classification – Negative Review Prediction |
| Dashboard | Tableau |
| Bahasa Pemrograman | Python |
| GitHub Repository | https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git |
| Versi Dokumen | 1.1 |
| Status | Project Baseline |

---

# 1. PROJECT OVERVIEW

## 1.1 Latar Belakang

Perkembangan industri retail dan e-commerce membuat ulasan pelanggan menjadi salah satu sumber informasi penting dalam memahami pengalaman dan kepuasan pelanggan terhadap produk yang dibeli.

Ulasan pelanggan tidak hanya memberikan gambaran mengenai tingkat kepuasan melalui rating, tetapi juga menyimpan informasi berupa pengalaman, keluhan, dan penilaian pelanggan terhadap produk.

Namun, banyaknya ulasan membuat proses identifikasi masalah secara manual menjadi kurang efisien. Oleh karena itu, diperlukan sistem analitik yang mampu mengintegrasikan data ulasan, mengolahnya menjadi informasi terstruktur, mengukur indikator kepuasan pelanggan, serta mengidentifikasi potensi ulasan negatif menggunakan metode data mining.

Proyek ini membangun solusi Data Warehouse dan Business Intelligence menggunakan dataset ulasan produk Tokopedia tahun 2019.

Data akan diproses melalui tahapan Extract, Transform, Load (ETL), disimpan dalam data warehouse berbentuk star schema, dianalisis menggunakan metode klasifikasi, dan divisualisasikan melalui dashboard interaktif Tableau.

Hasil akhirnya diharapkan dapat memberikan informasi yang membantu pihak manajemen dalam mengevaluasi kepuasan pelanggan serta menentukan prioritas perbaikan produk dan kategori.

## 1.2 Permasalahan Bisnis

Permasalahan yang ingin dijawab:

1. Bagaimana mengetahui tingkat kepuasan pelanggan berdasarkan rating dan ulasan produk?
2. Kategori produk mana yang memiliki tingkat kepuasan paling tinggi dan rendah?
3. Produk mana yang memiliki indikasi permasalahan berdasarkan ulasan pelanggan?
4. Bagaimana mengidentifikasi ulasan negatif secara otomatis menggunakan data mining?
5. Bagaimana menyajikan informasi tersebut dalam dashboard untuk membantu pengambilan keputusan?

## 1.3 Solusi yang Dibangun

Solusi berupa sistem analitik yang memiliki lima komponen utama:

1. **Data Integration:** Mengintegrasikan dataset utama dan data pendukung.
2. **Data Warehouse:** Menyimpan data terstruktur menggunakan star schema di MySQL.
3. **ETL:** Membersihkan dan memindahkan data menggunakan Pentaho Data Integration.
4. **Data Mining:** Membangun model klasifikasi untuk memprediksi ulasan negatif.
5. **Business Intelligence:** Menampilkan KPI, hasil analisis, prediksi, dan rekomendasi melalui Tableau.

## 1.4 Tujuan Proyek

Membangun data warehouse dan sistem Business Intelligence untuk menganalisis kepuasan pelanggan berdasarkan ulasan produk Tokopedia serta menerapkan metode klasifikasi untuk mengidentifikasi potensi ulasan negatif sebagai dasar penyusunan rekomendasi bisnis.

## 1.5 Target Pengguna

| Pengguna | Kebutuhan |
|---|---|
| Executive / Management | Melihat kondisi kepuasan pelanggan dan KPI utama |
| Category Manager | Mengevaluasi performa kepuasan berdasarkan kategori |
| Product Manager | Mengidentifikasi produk dengan indikasi masalah |
| Quality Monitoring Team | Meninjau ulasan yang berpotensi negatif |

---

# 2. PROJECT SCOPE

## 2.1 In Scope

Pekerjaan yang termasuk dalam proyek:

- Analisis dataset utama dan data pendukung.
- Exploratory Data Analysis (EDA).
- Penentuan objective berdasarkan Balanced Scorecard.
- Penetapan minimal lima KPI.
- Perancangan star schema.
- Implementasi database MySQL.
- Pembuatan staging area.
- ETL menggunakan Pentaho Data Integration.
- Data quality checking.
- Implementasi model klasifikasi ulasan negatif.
- Evaluasi model data mining.
- Integrasi hasil prediksi ke database.
- Pembuatan dashboard interaktif Tableau.
- Penyusunan rekomendasi eksekutif.
- Penyusunan laporan dan dokumentasi penggunaan AI.
- Pengelolaan source code dan dokumentasi melalui Git dan GitHub.

## 2.2 Out of Scope

Fitur berikut tidak termasuk dalam proyek karena keterbatasan dataset:

- Prediksi churn pelanggan.
- Analisis repeat purchase.
- Analisis pertumbuhan penjualan.
- Analisis nilai transaksi.
- Analisis pembatalan pesanan.
- Analisis tren bulanan atau tahunan berdasarkan tanggal review.
- Identifikasi pelanggan individual.
- Analisis performa pengiriman berdasarkan waktu.
- Integrasi dengan sistem internal Tokopedia.

Jangan membuat data sintetis untuk mengisi atribut yang tidak tersedia seolah-olah merupakan data asli.

---

# 3. BALANCED SCORECARD DAN KPI

## 3.1 Perspektif Balanced Scorecard

**Customer Perspective**

Perspektif Customer dipilih karena dataset berisi informasi rating dan teks ulasan pelanggan yang dapat digunakan untuk mengevaluasi pengalaman serta tingkat kepuasan terhadap produk.

## 3.2 Business Objective

**Menganalisis dan meningkatkan kepuasan pelanggan berdasarkan ulasan produk Tokopedia melalui pengukuran rating, identifikasi kategori dan produk dengan indikasi masalah, serta prediksi potensi ulasan negatif.**

## 3.3 KPI yang Digunakan

Proyek menggunakan delapan KPI yang dapat dihitung dari atribut dataset.

| ID | KPI | Formula | Target Awal | Arah |
|---|---|---|---|---|
| KPI-01 | Average Customer Rating | AVG(rating) | >= 4,50 | Higher is Better |
| KPI-02 | Positive Review Rate | Rating 4–5 / Total Review x 100% | >= 90% | Higher is Better |
| KPI-03 | Negative Review Rate | Rating 1–2 / Total Review x 100% | <= 3% | Lower is Better |
| KPI-04 | Low Rating Rate | Rating 1–3 / Total Review x 100% | <= 8% | Lower is Better |
| KPI-05 | Total Review | COUNT(review) | Baseline / target cakupan proyek | Kontekstual |
| KPI-06 | Average Rating per Category | AVG(rating) per category | >= 4,50 | Higher is Better |
| KPI-07 | Products with Negative Reviews Rate | Produk dengan review rating 1–2 / seluruh produk x 100% | <= 15% | Lower is Better |
| KPI-08 | Review Text Completeness | Review tidak kosong / seluruh review x 100% | >= 98% | Higher is Better |

**Catatan penting:**

- Target KPI merupakan target awal akademik yang perlu disepakati kelompok dan dosen, bukan target resmi Tokopedia.
- KPI-05 merupakan indikator volume data, bukan ukuran langsung kepuasan.
- KPI-07 harus dilengkapi jumlah review per produk agar produk dengan satu ulasan tidak dibandingkan secara tidak adil dengan produk yang memiliki banyak ulasan.
- Status KPI harus selalu menunjukkan `ACHIEVED` atau `NOT ACHIEVED`.
- KPI harus mempunyai nilai aktual, target, formula, numerator, denominator, dan sumber data.

## 3.4 Aturan Status KPI

Untuk KPI dengan arah lebih tinggi lebih baik:

- ACHIEVED jika actual >= target.
- NOT ACHIEVED jika actual < target.

Untuk KPI dengan arah lebih rendah lebih baik:

- ACHIEVED jika actual <= target.
- NOT ACHIEVED jika actual > target.

KPI per kategori harus memiliki status masing-masing. Jangan hanya menggunakan rata-rata keseluruhan untuk menyatakan semua kategori berhasil.

---

# 4. DATA SOURCE DAN DATA UNDERSTANDING

## 4.1 Dataset Utama

Nama dataset:

**Tokopedia Product Reviews 2019**

Sumber:

https://huggingface.co/datasets/farhamu/tokopedia-product-reviews-2019

File:

`tokopedia-product-reviews-2019.csv`

Dataset merupakan data tabular yang berisi ulasan produk Tokopedia.

Berdasarkan pemeriksaan awal file yang dilampirkan:

| Informasi | Jumlah |
|---|---:|
| Total Records | 40.607 |
| Total Columns | 8 |
| Unique Categories | 5 |
| Unique Products | 3.664 |
| Unique Shops | 158 |
| Duplicate Entire Rows | 0 |

Angka di atas merupakan baseline awal dan wajib diverifikasi kembali menggunakan proses EDA.

## 4.2 Data Dictionary

| Column | Type | Description |
|---|---|---|
| text | String | Isi ulasan pelanggan |
| rating | Integer | Rating pelanggan 1–5 |
| category | String | Kategori produk |
| product_name | String | Nama produk |
| product_id | Integer | Identitas produk |
| sold | String | Informasi jumlah terjual pada atribut produk |
| shop_id | Integer | Identitas toko |
| product_url | String | URL produk |

## 4.3 Distribusi Kategori Awal

| Kategori | Jumlah Review |
|---|---:|
| elektronik | 15.897 |
| fashion | 8.910 |
| olahraga | 7.838 |
| handphone | 6.136 |
| pertukangan | 1.826 |

Jumlah keseluruhan: 40.607 review.

## 4.4 Distribusi Rating Awal

| Rating | Jumlah Review |
|---|---:|
| 1 | 543 |
| 2 | 382 |
| 3 | 1.825 |
| 4 | 7.546 |
| 5 | 30.311 |

Ringkasan baseline:

- Average Rating: sekitar 4,643.
- Positive Review Rate: sekitar 93,23%.
- Negative Review Rate: sekitar 2,28%.
- Low Rating Rate: sekitar 6,77%.

Angka tersebut harus dihitung ulang melalui notebook EDA sebelum digunakan sebagai hasil final.

## 4.5 Data Pendukung

Data pendukung digunakan untuk memperkaya proses analisis dan memenuhi kebutuhan integrasi sumber data pada instruksi tugas.

Pilihan yang direkomendasikan:

**Category Reference / Category Mapping**

Berisi pemetaan kategori asli ke kategori standar.

Contoh struktur:

| source_category | standard_category | category_group |
|---|---|---|
| elektronik | Electronics | Electronics |
| fashion | Fashion | Fashion |
| olahraga | Sports | Sports |
| handphone | Mobile Devices | Electronics |
| pertukangan | Tools & Hardware | Home Improvement |

Mapping di atas merupakan contoh rancangan, bukan klaim klasifikasi resmi dari Tokopedia.

Sumber mapping harus didokumentasikan. Jika mapping disusun manual oleh kelompok, tandai sebagai hasil kurasi internal.

Jika dosen mengharuskan dataset eksternal kedua, kelompok wajib mencari sumber pendukung yang valid, mencatat lisensinya, dan memastikan terdapat dasar integrasi yang benar. Jangan menganggap lookup buatan sendiri otomatis memenuhi persyaratan dataset eksternal.

Data BPS atau sumber resmi lain dapat digunakan sebagai data kontekstual dalam laporan, tetapi jangan menggabungkan data agregat nasional ke setiap baris review tanpa key dan granularitas yang sesuai.

## 4.6 Exploratory Data Analysis

EDA wajib dilakukan sebelum desain final warehouse dan modeling.

Analisis yang harus dikerjakan:

1. Dataset shape dan data types.
2. Missing values.
3. Duplicate records.
4. Distribusi rating.
5. Distribusi kategori.
6. Jumlah produk unik.
7. Jumlah toko unik.
8. Distribusi review per produk.
9. Distribusi review per toko.
10. Analisis nilai sold.
11. Panjang teks ulasan.
12. Teks kosong dan tidak informatif.
13. HTML entities dan karakter khusus.
14. Distribusi rating berdasarkan kategori.
15. Imbalance pada target klasifikasi.

Visual EDA minimum:

- Rating distribution.
- Category distribution.
- Rating by category.
- Review count by category.
- Review count by product.
- Review text length distribution.

Hasil EDA harus digunakan untuk menentukan aturan cleaning, desain dimensi, dan strategi data mining.

## 4.7 Data Quality Issues

| Permasalahan | Penanganan |
|---|---|
| sold berupa string | Konversi numerik dan validasi |
| sold memiliki nilai kosong | Simpan sebagai NULL |
| Teks mengandung HTML entities | Decode pada kolom hasil transformasi |
| Rating tidak valid | Masukkan ke reject table |
| Product ID memiliki atribut berbeda | Identifikasi dan dokumentasikan konflik |
| Teks kosong | Tandai dan analisis |
| Distribusi rating tidak seimbang | Gunakan evaluasi klasifikasi yang sesuai |
| Tidak ada tanggal | Tidak melakukan analisis tren waktu |
| Tidak ada customer ID | Tidak melakukan customer-level analysis |

**Aturan sold:** jangan menjumlahkan kolom sold pada tabel fakta review karena nilainya dapat berulang pada setiap review produk. Simpan sebagai atribut snapshot pada dimensi produk setelah aturan deduplikasi ditentukan.

---

# 5. SYSTEM ARCHITECTURE

## 5.1 Arsitektur Sistem

```text
                  DATA SOURCES
                       |
             +---------+---------+
             |                   |
       Main Dataset         Supporting Data
       Tokopedia CSV        Category Mapping
             |                   |
             +---------+---------+
                       |
                       v
             PENTAHO DATA INTEGRATION
                       |
              EXTRACT - TRANSFORM
                       |
                      LOAD
                       |
                       v
                  MYSQL DATABASE
                       |
                DATA WAREHOUSE
                  STAR SCHEMA
                       |
              +--------+--------+
              |                 |
              v                 v
         DATA MINING        KPI QUERIES
          PYTHON            SQL / MySQL
              |                 |
              v                 |
       PREDICTION TABLE         |
              |                 |
              +--------+--------+
                       |
                       v
                    TABLEAU
                       |
                       v
             INTERACTIVE DASHBOARD
                       |
                       v
             EXECUTIVE INSIGHTS
             AND RECOMMENDATIONS
```

## 5.2 Technology Stack

| Komponen | Teknologi |
|---|---|
| Dataset | CSV / Hugging Face |
| EDA | Python, Pandas, NumPy |
| Visualization EDA | Matplotlib, Seaborn |
| ETL | Pentaho Data Integration |
| Database | MySQL 8.x |
| Data Mining | Python, Scikit-learn |
| Text Processing | TF-IDF |
| Dashboard | Tableau |
| Documentation | Markdown |
| Diagram | Draw.io / Mermaid |
| Version Control | Git / GitHub |

## 5.3 Data Flow

1. Dataset CSV dibaca dan diperiksa.
2. Data pendukung disiapkan.
3. Pentaho melakukan proses extract.
4. Data dibersihkan dan ditransformasikan.
5. Data dimasukkan ke staging.
6. Data dimuat ke tabel dimensi.
7. Data dimuat ke tabel fakta.
8. MySQL menyimpan data warehouse.
9. Python membaca data untuk training dan evaluasi model.
10. Hasil prediksi disimpan pada tabel prediksi.
11. Tableau terhubung ke MySQL.
12. Dashboard menampilkan KPI dan predictive insights.

---

# 6. DATA WAREHOUSE DESIGN

## 6.1 Warehouse Design Objective

Membangun data warehouse yang dapat menyimpan data ulasan produk secara terstruktur, mendukung perhitungan KPI, dan menyediakan data yang konsisten untuk dashboard serta analisis prediktif.

## 6.2 Fact Table Grain

Grain:

**Satu record pada fact_review mewakili satu ulasan produk dari dataset sumber yang valid.**

Grain tidak boleh berubah selama proses ETL dan analisis.

## 6.3 Star Schema

Tabel fakta:

- fact_review

Tabel dimensi:

- dim_product
- dim_shop
- dim_category
- dim_rating

Tabel tambahan:

- fact_review_prediction
- staging_tokopedia_reviews
- etl_batch_log
- etl_reject_log

## 6.4 Struktur Relasi

```text
erDiagram
    DIM_PRODUCT ||--o{ FACT_REVIEW : product
    DIM_SHOP ||--o{ FACT_REVIEW : shop
    DIM_CATEGORY ||--o{ FACT_REVIEW : category
    DIM_RATING ||--o{ FACT_REVIEW : rating
    FACT_REVIEW ||--o{ FACT_REVIEW_PREDICTION : prediction

    DIM_PRODUCT {
        int product_key PK
        bigint product_id UK
        varchar product_name
        varchar product_url
        int shop_key FK
        int category_key FK
        int sold_count_snapshot
    }

    DIM_SHOP {
        int shop_key PK
        bigint shop_id UK
    }

    DIM_CATEGORY {
        int category_key PK
        varchar category_name
        varchar standard_category
        varchar category_group
    }

    DIM_RATING {
        int rating_key PK
        int rating_value
        varchar rating_label
        boolean is_positive
        boolean is_low_rating
        boolean is_negative
    }

    FACT_REVIEW {
        bigint review_key PK
        char source_review_id UK
        int product_key FK
        int shop_key FK
        int category_key FK
        int rating_key FK
        text review_text
        int review_text_length
        int review_count
        int low_rating_flag
        int negative_review_flag
    }

    FACT_REVIEW_PREDICTION {
        bigint prediction_key PK
        bigint review_key FK
        varchar model_version
        boolean predicted_negative_flag
        decimal negative_probability
        datetime prediction_timestamp
    }
```

## 6.5 Dimensional Table Definition

### dim_product

Menyimpan informasi produk.

Kolom:

- product_key (PK)
- product_id (Business Key)
- product_name
- product_url
- shop_key (FK)
- category_key (FK)
- sold_count_snapshot

Satu product_id hanya memiliki satu record pada dimensi untuk snapshot dataset ini.

Jika ditemukan konflik atribut pada product_id yang sama, lakukan profiling dan tetapkan aturan survivorship.

### dim_shop

Menyimpan identitas toko.

Kolom:

- shop_key (PK)
- shop_id (Business Key)

Jangan mengarang nama atau lokasi toko karena tidak tersedia dalam dataset.

### dim_category

Menyimpan kategori produk.

Kolom:

- category_key (PK)
- category_name
- standard_category
- category_group
- category_source

### dim_rating

Menyimpan referensi rating.

Kolom:

- rating_key (PK)
- rating_value
- rating_label
- is_positive
- is_low_rating
- is_negative

### fact_review

Menyimpan fakta ulasan pelanggan.

Kolom:

- review_key (PK)
- source_review_id
- product_key (FK)
- shop_key (FK)
- category_key (FK)
- rating_key (FK)
- review_text
- review_text_length
- review_count
- low_rating_flag
- negative_review_flag
- loaded_at

Measure utama:

- Review Count
- Average Rating
- Positive Review Count
- Negative Review Count
- Low Rating Count

`source_review_id` harus dibuat secara deterministik karena sumber tidak menyediakan review_id. Dokumentasikan strategi hashing dan kemungkinan dua ulasan identik memiliki hash yang sama.

## 6.6 DDL Implementation

Gunakan MySQL 8.x.

Baseline DDL:

```sql
CREATE DATABASE IF NOT EXISTS tokopedia_dw
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE tokopedia_dw;

CREATE TABLE dim_shop (
    shop_key INT AUTO_INCREMENT PRIMARY KEY,
    shop_id BIGINT NOT NULL UNIQUE
);

CREATE TABLE dim_category (
    category_key INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    standard_category VARCHAR(100),
    category_group VARCHAR(100),
    category_source VARCHAR(500)
);

CREATE TABLE dim_rating (
    rating_key TINYINT PRIMARY KEY,
    rating_value TINYINT NOT NULL UNIQUE,
    rating_label VARCHAR(50) NOT NULL,
    is_positive BOOLEAN NOT NULL,
    is_low_rating BOOLEAN NOT NULL,
    is_negative BOOLEAN NOT NULL,
    CHECK (rating_value BETWEEN 1 AND 5)
);

CREATE TABLE dim_product (
    product_key INT AUTO_INCREMENT PRIMARY KEY,
    product_id BIGINT NOT NULL UNIQUE,
    product_name VARCHAR(500) NOT NULL,
    product_url VARCHAR(500),
    shop_key INT NOT NULL,
    category_key INT NOT NULL,
    sold_count_snapshot INT,
    FOREIGN KEY (shop_key)
        REFERENCES dim_shop(shop_key),
    FOREIGN KEY (category_key)
        REFERENCES dim_category(category_key)
);

CREATE TABLE fact_review (
    review_key BIGINT AUTO_INCREMENT PRIMARY KEY,
    source_review_id CHAR(64) NOT NULL UNIQUE,
    product_key INT NOT NULL,
    shop_key INT NOT NULL,
    category_key INT NOT NULL,
    rating_key TINYINT NOT NULL,
    review_text TEXT NOT NULL,
    review_text_length INT NOT NULL,
    review_count TINYINT NOT NULL DEFAULT 1,
    low_rating_flag TINYINT NOT NULL,
    negative_review_flag TINYINT NOT NULL,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_key)
        REFERENCES dim_product(product_key),
    FOREIGN KEY (shop_key)
        REFERENCES dim_shop(shop_key),
    FOREIGN KEY (category_key)
        REFERENCES dim_category(category_key),
    FOREIGN KEY (rating_key)
        REFERENCES dim_rating(rating_key)
);

CREATE INDEX idx_review_product
ON fact_review(product_key);

CREATE INDEX idx_review_shop
ON fact_review(shop_key);

CREATE INDEX idx_review_category
ON fact_review(category_key);

CREATE INDEX idx_review_rating
ON fact_review(rating_key);
```

DDL tersebut adalah baseline desain. Sebelum eksekusi final, periksa konflik atribut produk dan sesuaikan tipe data dengan hasil profiling.

---

# 7. ETL IMPLEMENTATION — PENTAHO DATA INTEGRATION

## 7.1 Tujuan

Melakukan proses Extract, Transform, dan Load dari dataset utama dan sumber pendukung ke MySQL Data Warehouse.

Pentaho Data Integration merupakan tools utama ETL dan harus benar-benar digunakan dalam implementasi.

## 7.2 Extract

Sumber:

- Tokopedia CSV.
- Category mapping / supporting reference.

Proses:

1. Membaca CSV.
2. Mengidentifikasi header.
3. Mengatur delimiter dan encoding.
4. Mengatur tipe data awal.
5. Memasukkan data mentah ke staging.

## 7.3 Transform

Transformasi:

1. Trim whitespace.
2. Normalisasi teks.
3. Decode HTML entities.
4. Validasi rating.
5. Konversi sold menjadi integer.
6. Menangani NULL.
7. Normalisasi kategori.
8. Menghitung panjang review.
9. Membuat flag rating.
10. Menghilangkan duplikasi sesuai kebijakan.
11. Membuat source_review_id.
12. Lookup surrogate key.
13. Menangani error dan reject records.

## 7.4 Load

Urutan load:

1. Load dim_shop.
2. Load dim_category.
3. Load dim_rating.
4. Load dim_product.
5. Load fact_review.
6. Validasi seluruh foreign key.
7. Catat hasil proses ETL.

## 7.5 Struktur File Pentaho

```text
etl/
├── transformations/
│   ├── 01_extract_staging.ktr
│   ├── 02_load_dim_shop.ktr
│   ├── 03_load_dim_category.ktr
│   ├── 04_load_dim_rating.ktr
│   ├── 05_load_dim_product.ktr
│   ├── 06_load_fact_review.ktr
│   └── 07_data_quality_check.ktr
│
├── jobs/
│   └── run_tokopedia_dw.kjb
│
├── logs/
└── README.md
```

## 7.6 Pentaho Components

Step yang dapat digunakan sesuai ketersediaan versi:

- CSV File Input
- Table Output
- Select Values
- String Operations
- Calculator
- Filter Rows
- Database Lookup
- Insert / Update
- Replace in String
- Write to Log
- Write to Log Table

## 7.7 ETL Validation

Setelah proses ETL, lakukan validasi:

- Jumlah data sumber.
- Jumlah data staging.
- Jumlah data valid.
- Jumlah data reject.
- Jumlah data fact.
- Jumlah dimensi unik.
- Foreign key integrity.
- Duplicate check.
- Rating validity.
- Konsistensi agregasi rating.

ETL harus idempotent, yaitu dijalankan ulang tanpa menggandakan data.

---

# 8. DATA MINING — NEGATIVE REVIEW CLASSIFICATION

## 8.1 Objective

Membangun model klasifikasi untuk mengidentifikasi ulasan yang berpotensi negatif berdasarkan teks ulasan pelanggan.

Model digunakan untuk membantu tim monitoring menemukan review yang perlu diperiksa lebih lanjut.

## 8.2 Target Variable

Target:

`negative_review`

Aturan:

- Rating 1–2 = 1 (Negative Review).
- Rating 3–5 = 0 (Non-Negative Review).

Jumlah kelas awal:

- Negative: 925 review.
- Non-Negative: 39.682 review.

Distribusi kelas sangat tidak seimbang sehingga evaluasi tidak boleh hanya menggunakan accuracy.

## 8.3 Features

Fitur yang dapat digunakan:

| Feature | Metode |
|---|---|
| text | TF-IDF |
| category | One-Hot Encoding |
| product_name | Optional categorical feature |

Dilarang menggunakan rating sebagai fitur karena rating menjadi dasar pembentukan target.

Hindari fitur turunan rating karena akan menyebabkan target leakage.

## 8.4 Text Preprocessing

Langkah preprocessing:

1. Lowercase.
2. HTML decoding.
3. Menghapus whitespace berlebih.
4. Normalisasi teks.
5. Membersihkan karakter yang tidak diperlukan.
6. Mempertahankan kata negasi.
7. Mempertahankan kata sentimen.
8. Menguji stemming bahasa Indonesia sebagai eksperimen tambahan.

Jangan melakukan preprocessing berlebihan.

Gunakan pipeline agar proses fitting TF-IDF hanya dilakukan pada data training.

## 8.5 Model yang Digunakan

Model utama yang direkomendasikan:

1. DummyClassifier.
2. Logistic Regression + TF-IDF.
3. Linear Support Vector Classifier + TF-IDF.

Gunakan class_weight balanced sebagai eksperimen untuk menangani imbalance.

Model final dipilih berdasarkan hasil evaluasi, bukan berdasarkan asumsi bahwa satu algoritma pasti lebih baik.

## 8.6 Data Splitting

Gunakan:

- Train: 80%.
- Test: 20%.
- Stratified split.
- Random state: 42.

Jika memungkinkan, lakukan evaluasi tambahan berdasarkan pengelompokan product_id untuk mengetahui kemampuan generalisasi pada produk yang belum pernah dilihat model.

Jangan menggunakan test set untuk tuning model.

## 8.7 Evaluation Metrics

Metrik evaluasi:

- Confusion Matrix.
- Precision.
- Recall.
- F1-score.
- Macro F1.
- PR-AUC / Average Precision.
- ROC-AUC sebagai metrik tambahan.
- Classification Report.

Fokus evaluasi pada kelas Negative Review.

Jelaskan trade-off precision dan recall.

Jangan mengklaim model bagus hanya karena accuracy tinggi.

## 8.8 Prediction Output

Buat tabel:

`fact_review_prediction`

Kolom:

- prediction_key
- review_key
- model_version
- predicted_negative_flag
- negative_probability (jika tersedia secara valid)
- prediction_timestamp
- actual_negative_flag
- is_correct

Hasil prediksi harus disimpan terpisah dari rating aktual.

## 8.9 Expected Insights

Model diharapkan membantu:

- Mengidentifikasi review yang berpotensi negatif.
- Menentukan kategori dengan indikasi review negatif.
- Menemukan produk yang perlu ditinjau.
- Membantu prioritas pemeriksaan ulasan.
- Memberikan informasi tambahan untuk rekomendasi bisnis.

Model bukan pengganti verifikasi manusia dan tidak membuktikan penyebab ketidakpuasan.

---

# 9. TABLEAU DASHBOARD REQUIREMENTS

## 9.1 Tujuan Dashboard

Membangun dashboard interaktif menggunakan Tableau untuk menyajikan KPI kepuasan pelanggan, performa kategori, analisis produk/toko, dan hasil klasifikasi ulasan negatif.

Dashboard harus mampu menjawab seluruh KPI dan menyediakan informasi yang mudah dipahami oleh pihak manajemen.

## 9.2 Data Connection

Tableau harus terhubung dengan MySQL Data Warehouse.

Tabel yang digunakan:

- fact_review
- dim_product
- dim_shop
- dim_category
- dim_rating
- fact_review_prediction

Gunakan relasi berdasarkan foreign key yang sesuai.

Pilih koneksi Live atau Extract berdasarkan kebutuhan dan kemampuan lingkungan. Dokumentasikan pilihan tersebut.

Jangan melakukan join yang menyebabkan duplikasi baris fakta.

## 9.3 Dashboard Structure

### Dashboard 1 — Executive Overview

Tujuan: Memberikan gambaran umum tingkat kepuasan pelanggan.

Komponen:

- Total Reviews.
- Average Rating.
- Positive Review Rate.
- Negative Review Rate.
- Low Rating Rate.
- KPI Achievement Status.
- Rating Distribution.
- Review Distribution by Category.
- Executive Summary.
- Key Recommendations.

### Dashboard 2 — Category Performance

Tujuan: Mengevaluasi kepuasan pelanggan berdasarkan kategori produk.

Visualisasi:

- Average Rating by Category.
- Positive Review Rate by Category.
- Negative Review Rate by Category.
- Low Rating Rate by Category.
- Total Reviews by Category.
- KPI Status per Category.
- Category Ranking.

### Dashboard 3 — Product & Shop Analysis

Tujuan: Mengidentifikasi produk dan toko yang perlu dievaluasi.

Visualisasi:

- Top Products by Review Count.
- Products with Highest Negative Review Rate.
- Average Rating by Product.
- Negative Review Count by Shop.
- Review Details.
- Product URL.

Gunakan minimum review threshold untuk menghindari ranking yang menyesatkan.

### Dashboard 4 — Predictive Insights

Tujuan: Menampilkan hasil data mining.

Visualisasi:

- Predicted Negative Reviews.
- Predicted Negative Rate.
- Actual vs Predicted Classification.
- Confusion Matrix.
- Model Performance Metrics.
- Review Priority List.
- Predicted Negative Reviews by Category.

Pisahkan hasil aktual dan prediksi.

## 9.4 Filters dan Interactivity

Dashboard minimal menyediakan:

- Category Filter.
- Product Filter.
- Shop Filter.
- Rating Filter.
- Predicted Negative Filter.

Interaksi:

- Filter antarvisual.
- Tooltip.
- Highlight.
- Drill-down kategori ke produk.
- Detail review.
- Dashboard navigation.

## 9.5 Tableau Calculated Fields

Contoh calculated field yang perlu dibuat.

**Total Reviews**

```text
COUNT([Review Key])
```

**Average Rating**

```text
AVG([Rating Value])
```

**Positive Review Rate**

```text
SUM(
    IF [Rating Value] >= 4 THEN 1 ELSE 0 END
)
/
COUNT([Review Key])
```

**Negative Review Rate**

```text
SUM(
    IF [Rating Value] <= 2 THEN 1 ELSE 0 END
)
/
COUNT([Review Key])
```

**Low Rating Rate**

```text
SUM(
    IF [Rating Value] <= 3 THEN 1 ELSE 0 END
)
/
COUNT([Review Key])
```

**KPI Status Average Rating**

```text
IF [Average Rating] >= 4.5
THEN "ACHIEVED"
ELSE "NOT ACHIEVED"
END
```

**KPI Status Negative Review Rate**

```text
IF [Negative Review Rate] <= 0.03
THEN "ACHIEVED"
ELSE "NOT ACHIEVED"
END
```

Catatan implementasi:

- Contoh formula perlu disesuaikan dengan agregasi Tableau yang digunakan.
- Gunakan format persentase untuk rate.
- Perhatikan level of detail ketika menghitung KPI per kategori dan produk.
- Hindari penggunaan SUM pada field yang bukan additive measure.
- Gunakan denominator yang konsisten.
- Validasi setiap calculated field dengan SQL MySQL.

## 9.6 Dashboard Design Guidelines

Gaya visual:

- Modern.
- Professional.
- Clean.
- Minimalist.
- Executive-oriented.

Prinsip desain:

1. KPI utama ditempatkan pada bagian atas.
2. Status KPI terlihat jelas.
3. Grafik menggunakan warna konsisten.
4. Informasi tidak terlalu padat.
5. Gunakan label yang mudah dipahami.
6. Sertakan jumlah sampel pada visual persentase.
7. Gunakan tooltip untuk detail.
8. Bedakan actual dan prediction.
9. Hindari visual tren waktu karena tanggal review tidak tersedia.

## 9.7 Dashboard Publishing

Dashboard harus dipublikasikan secara online melalui Tableau Public atau Tableau Server/Cloud sesuai ketersediaan akses.

Jika menggunakan Tableau Public:

- Pastikan data yang dipublikasikan memang boleh dibagikan secara publik.
- Jangan menyertakan credential.
- Jangan mempublikasikan data sensitif.
- Uji tautan dari browser lain atau mode incognito.

Jika menggunakan Tableau Server/Cloud, pastikan dosen memiliki akses.

Output:

- File `.twb` atau `.twbx`.
- Link dashboard online.
- Screenshot setiap dashboard.
- Dokumentasi koneksi MySQL.

---

# 10. EXECUTIVE RECOMMENDATIONS

Rekomendasi harus dihasilkan berdasarkan temuan aktual dari KPI dan model.

Contoh arah rekomendasi:

1. **Category Improvement:** Prioritaskan kategori dengan negative review rate tinggi dan volume ulasan memadai.
2. **Product Evaluation:** Lakukan pemeriksaan produk dengan rating rendah secara berulang.
3. **Customer Experience:** Analisis tema keluhan pelanggan dari teks ulasan yang telah diverifikasi.
4. **Review Monitoring:** Gunakan model klasifikasi untuk membantu menyaring ulasan negatif.
5. **Data Improvement:** Pada pengembangan berikutnya, tambahkan data tanggal, transaksi, dan pelanggan agar analisis temporal dan customer behavior dapat dilakukan.

Jangan membuat rekomendasi spesifik sebagai hasil penelitian sebelum hasil analisis tersedia.

---

# 11. PROJECT FOLDER STRUCTURE

Gunakan struktur berikut:

```text
tokopedia-dwbi/
│
├── PRD.md
├── MASTER_PROMPT.md
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   │   └── tokopedia-product-reviews-2019.csv
│   ├── reference/
│   │   └── category_mapping.csv
│   └── processed/
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_modeling.ipynb
│   └── 03_model_evaluation.ipynb
│
├── database/
│   ├── 01_create_database.sql
│   ├── 02_create_dimensions.sql
│   ├── 03_create_fact.sql
│   ├── 04_seed_dimensions.sql
│   ├── 05_create_prediction_table.sql
│   ├── 06_kpi_views.sql
│   └── 07_validation.sql
│
├── etl/
│   ├── transformations/
│   ├── jobs/
│   ├── logs/
│   └── README.md
│
├── src/
│   ├── preprocessing/
│   ├── modeling/
│   └── evaluation/
│
├── models/
│   ├── artifacts/
│   └── metrics/
│
├── tableau/
│   ├── workbook/
│   ├── exports/
│   ├── screenshots/
│   ├── calculated_fields.md
│   └── README.md
│
├── docs/
│   ├── data_dictionary.md
│   ├── kpi_definition.md
│   ├── star_schema.md
│   ├── etl_documentation.md
│   ├── model_documentation.md
│   ├── architecture.md
│   ├── test_plan.md
│   ├── demo_script.md
│   └── ai-evidence/
│
└── report/
    ├── report_draft.md
    └── final_report.pdf
```

Struktur folder dapat disesuaikan jika ditemukan kebutuhan teknis yang lebih tepat. Setiap perubahan struktur harus didokumentasikan dan tetap menjaga keteraturan repository.

---

# 12. PROJECT EXECUTION ROADMAP

Pengerjaan wajib mengikuti urutan berikut agar setiap komponen memiliki dasar yang jelas dan saling terintegrasi.

**ATURAN VERSION CONTROL WAJIB:**

Setiap fase yang telah selesai harus melalui proses berikut sebelum fase berikutnya dimulai:

1. Pastikan seluruh aktivitas fase telah diselesaikan.
2. Pastikan seluruh output dan file yang dibutuhkan tersedia.
3. Jalankan pengujian dan validasi sesuai fase.
4. Perbaiki error yang ditemukan.
5. Perbarui dokumentasi dan progress.
6. Periksa perubahan menggunakan Git.
7. Stage hanya file proyek yang relevan.
8. Buat commit dengan pesan yang deskriptif.
9. Push commit ke repository GitHub.
10. Verifikasi bahwa push berhasil dan branch lokal sudah sinkron dengan remote.
11. Setelah seluruh langkah berhasil, lanjutkan ke fase berikutnya.

Repository utama:

https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git

Branch utama:

`main`

Gunakan branch yang sesuai dengan kondisi repository. Jangan mengasumsikan branch selalu bernama `main`; periksa terlebih dahulu.

**Fase tidak dianggap selesai jika commit dan push belum berhasil.**

Jika push gagal karena autentikasi, koneksi, konflik, atau masalah permission:

- Diagnosis penyebabnya.
- Jangan menghapus perubahan lokal.
- Jangan melakukan force push secara sembarangan.
- Jangan melanjutkan ke fase berikutnya.
- Laporkan masalah dan langkah yang diperlukan.

Jangan memasukkan credential, password, token, file `.env`, atau file sensitif ke GitHub.

## PHASE 0 — Project Initialization

Aktivitas:

1. Membaca instruksi tugas.
2. Membaca PRD.
3. Memeriksa dataset.
4. Memeriksa tools dan environment.
5. Membuat struktur folder.
6. Menghubungkan workspace ke repository GitHub yang telah ditentukan.
7. Memeriksa remote URL dan branch aktif.
8. Memeriksa status repository sebelum melakukan perubahan.
9. Membuat README.
10. Menyiapkan `.gitignore`.
11. Menyiapkan dokumentasi environment.

Repository:

`https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git`

Output:

- Project directory.
- README.
- Dataset tersedia jika file memang tersedia.
- Environment siap.
- Git repository terhubung.
- `.gitignore`.

Definition of Done:

Seluruh kebutuhan awal telah diperiksa dan proyek siap dikerjakan. Repository GitHub telah terhubung dengan benar.

**Git Checkpoint PHASE 0:**

Setelah output PHASE 0 selesai, diuji, dan diverifikasi:

- Commit perubahan PHASE 0.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 1 sebelum checkpoint berhasil.

## PHASE 1 — Data Understanding & EDA

Aktivitas:

1. Load CSV menggunakan Pandas.
2. Memeriksa shape dan tipe data.
3. Memeriksa missing values.
4. Memeriksa duplicate.
5. Menganalisis distribusi rating.
6. Menganalisis kategori.
7. Menganalisis produk dan toko.
8. Menganalisis sold.
9. Menganalisis panjang teks.
10. Mengidentifikasi data quality issues.
11. Menyusun hasil EDA.

Output:

- `01_eda.ipynb`
- Data dictionary.
- EDA charts.
- EDA summary.

Definition of Done:

Seluruh karakteristik dataset diketahui dan dapat direproduksi.

**Git Checkpoint PHASE 1:**

Setelah EDA selesai, seluruh notebook dapat dijalankan, hasil analisis tervalidasi, dan dokumentasi tersedia:

- Commit perubahan PHASE 1.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 2 sebelum checkpoint berhasil.

## PHASE 2 — BSC & KPI Definition

Aktivitas:

1. Menetapkan perspektif Customer.
2. Menetapkan objective.
3. Menentukan KPI.
4. Menentukan formula.
5. Menentukan target.
6. Menentukan status.
7. Memvalidasi KPI dengan ketersediaan kolom.

Output:

- `kpi_definition.md`
- KPI matrix.

Definition of Done:

Minimal lima KPI memiliki definisi dan dapat dihitung.

**Git Checkpoint PHASE 2:**

Setelah seluruh KPI memiliki definisi, formula, target, arah, dan sumber data yang jelas:

- Commit perubahan PHASE 2.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 3 sebelum checkpoint berhasil.

## PHASE 3 — Data Warehouse Design

Aktivitas:

1. Menentukan grain.
2. Menentukan tabel fakta.
3. Menentukan tabel dimensi.
4. Menentukan measures.
5. Membuat star schema.
6. Membuat ERD.
7. Membuat DDL.
8. Membuat database MySQL.
9. Menguji foreign key.

Output:

- ERD.
- Star schema.
- SQL scripts.
- MySQL database.

Definition of Done:

Warehouse berhasil dibuat dan seluruh relasi valid.

**Git Checkpoint PHASE 3:**

Setelah desain, DDL, dan validasi database selesai:

- Commit perubahan PHASE 3.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 4 sebelum checkpoint berhasil.

## PHASE 4 — Pentaho ETL

Aktivitas:

1. Membuat koneksi MySQL.
2. Membuat staging.
3. Membaca CSV.
4. Melakukan cleaning.
5. Melakukan transformasi.
6. Mengintegrasikan supporting data.
7. Melakukan lookup dimensi.
8. Melakukan load fact.
9. Menambahkan logging.
10. Menjalankan validasi.

Output:

- KTR files.
- KJB file.
- ETL logs.
- Loaded warehouse.

Definition of Done:

ETL berhasil, data tervalidasi, dan proses rerun tidak menggandakan record.

**Git Checkpoint PHASE 4:**

Setelah seluruh transformasi dan job Pentaho selesai dibuat serta diuji:

- Commit perubahan PHASE 4.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 5 sebelum checkpoint berhasil.

## PHASE 5 — KPI SQL Implementation

Aktivitas:

1. Membuat query KPI.
2. Membuat SQL views.
3. Menghitung actual value.
4. Membandingkan actual dengan target.
5. Membuat status KPI.
6. Memvalidasi hasil terhadap EDA.

Output:

- KPI SQL.
- KPI views.
- KPI validation.

Definition of Done:

Seluruh KPI menghasilkan nilai yang konsisten dan dapat digunakan Tableau.

**Git Checkpoint PHASE 5:**

Setelah seluruh query dan view KPI berhasil dijalankan serta divalidasi:

- Commit perubahan PHASE 5.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 6 sebelum checkpoint berhasil.

## PHASE 6 — Data Mining

Aktivitas:

1. Menentukan target.
2. Menyiapkan fitur.
3. Melakukan preprocessing.
4. Membagi train/test.
5. Membuat baseline.
6. Melatih model.
7. Mengevaluasi model.
8. Memilih model.
9. Menyimpan model.
10. Membuat prediksi.
11. Menyimpan prediksi ke MySQL.

Output:

- Modeling notebook.
- Evaluation notebook.
- Model artifact.
- Evaluation metrics.
- Prediction table.

Definition of Done:

Model berhasil dilatih dan dievaluasi dengan metrik yang sesuai.

**Git Checkpoint PHASE 6:**

Setelah model, evaluasi, dan dokumentasi selesai:

- Commit perubahan PHASE 6.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Periksa ukuran file model dan notebook sebelum push. Jangan memasukkan artifact berukuran besar tanpa mempertimbangkan batas GitHub atau menggunakan mekanisme penyimpanan yang sesuai.

Jangan mulai PHASE 7 sebelum checkpoint berhasil.

## PHASE 7 — Tableau Dashboard Development

Aktivitas:

1. Menghubungkan Tableau dengan MySQL.
2. Membuat data model.
3. Membuat calculated fields.
4. Membuat KPI cards.
5. Membuat visualisasi.
6. Membuat filter.
7. Membuat empat dashboard.
8. Menggabungkan dashboard menjadi satu workbook.
9. Memvalidasi hasil terhadap SQL.
10. Mempublikasikan dashboard.

Output:

- Tableau workbook.
- Dashboard screenshots.
- Dashboard URL.
- Tableau documentation.

Definition of Done:

Dashboard interaktif, seluruh KPI memiliki status, dan dapat diakses secara online oleh dosen.

**Git Checkpoint PHASE 7:**

Setelah workbook, dokumentasi, screenshot, dan informasi publikasi tersedia:

- Commit perubahan PHASE 7.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 8 sebelum checkpoint berhasil.

## PHASE 8 — Report Documentation

Susunan laporan wajib:

1. Sampul.
2. Perumusan Objective, Balanced Scorecard, dan KPI.
3. Analisis Sumber Data.
4. Star Schema.
5. Implementasi ETL.
6. Implementasi Data Mining.
7. Perancangan Dashboard KPI.
8. Pembagian Tugas Anggota Tim.
9. Lampiran Bukti Penggunaan AI.

Tambahan:

- Daftar isi.
- Daftar tabel.
- Daftar gambar.
- Daftar pustaka.
- Lampiran teknis.

Output:

`final_report.pdf`

Definition of Done:

Seluruh struktur laporan terpenuhi dan seluruh informasi sesuai hasil implementasi.

**Git Checkpoint PHASE 8:**

Setelah laporan dan dokumentasi selesai serta diperiksa:

- Commit perubahan PHASE 8.
- Push ke repository GitHub.
- Verifikasi commit berhasil berada di remote.

Jangan mulai PHASE 9 sebelum checkpoint berhasil.

## PHASE 9 — Testing & Final Demo

Aktivitas:

1. Memvalidasi data warehouse.
2. Memvalidasi ETL.
3. Memvalidasi KPI.
4. Memvalidasi model.
5. Memvalidasi Tableau.
6. Memeriksa akses dashboard.
7. Memeriksa PDF.
8. Memeriksa bukti AI.
9. Menyiapkan demo.
10. Memastikan setiap anggota memahami proyek.

Output:

- Final checklist.
- Demo script.
- Final PDF.
- Dashboard link.
- AI evidence.

Definition of Done:

Seluruh deliverables siap dikumpulkan dan didemonstrasikan.

**Git Checkpoint PHASE 9:**

Setelah seluruh pengujian final selesai dan seluruh dokumentasi diperbarui:

- Commit perubahan PHASE 9.
- Push ke repository GitHub.
- Verifikasi branch lokal dan remote telah sinkron.
- Pastikan repository memiliki versi final proyek.

---

# 13. TEAM RESPONSIBILITIES

Tim terdiri dari empat mahasiswa.

Pembagian tanggung jawab yang direkomendasikan:

| Anggota | Role | Tanggung Jawab |
|---|---|---|
| Anggota 1 | Business Analyst | Objective, BSC, KPI, analisis bisnis, koordinasi laporan |
| Anggota 2 | Data Engineer | EDA, database, star schema, DDL, data quality |
| Anggota 3 | ETL & Data Scientist | Pentaho, data processing, classification, model evaluation |
| Anggota 4 | BI Developer | Tableau, calculated fields, dashboard, publikasi, dokumentasi |

Seluruh anggota wajib memahami alur proyek secara keseluruhan.

Nama, NIM, dan pembagian tugas final harus diisi sesuai kontribusi nyata.

---

# 14. AI USAGE EVIDENCE

Penggunaan AI wajib didokumentasikan sesuai instruksi tugas.

Tahapan yang dapat dibantu AI:

| Tahap | Pemanfaatan AI |
|---|---|
| EDA | Membantu analisis dan pembuatan kode |
| Data Warehouse | Membantu perancangan star schema dan DDL |
| ETL | Membantu konfigurasi dan troubleshooting Pentaho |
| Data Mining | Membantu preprocessing dan evaluasi model |
| Tableau | Membantu calculated fields dan desain dashboard |
| Documentation | Membantu penyusunan dokumentasi |

Bukti yang harus disiapkan:

- Link percakapan AI.
- File HTML hasil ekspor.
- Prompt yang digunakan.
- Ringkasan bantuan AI.
- Validasi yang dilakukan anggota.

Jangan membuat bukti AI fiktif.

---

# 15. TESTING & ACCEPTANCE CRITERIA

| ID | Komponen | Acceptance Criteria |
|---|---|---|
| AC-01 | Dataset | CSV terbaca dengan benar |
| AC-02 | EDA | Seluruh statistik dapat direproduksi |
| AC-03 | Data Quality | Missing dan invalid ditangani |
| AC-04 | Star Schema | Tabel fakta dan dimensi tersedia |
| AC-05 | Database | Foreign key valid |
| AC-06 | ETL | Pentaho berhasil melakukan load |
| AC-07 | ETL Rerun | Tidak ada duplikasi akibat rerun |
| AC-08 | Reconciliation | Hasil warehouse sesuai sumber valid |
| AC-09 | KPI | Minimal lima KPI dapat dihitung |
| AC-10 | KPI Status | Semua KPI memiliki status |
| AC-11 | Data Mining | Model berhasil dilatih |
| AC-12 | Model Evaluation | Metrik per kelas tersedia |
| AC-13 | Prediction | Hasil prediksi tersimpan terpisah |
| AC-14 | Tableau | Dashboard dapat menampilkan data warehouse |
| AC-15 | Dashboard | Semua KPI dapat dijawab |
| AC-16 | Publishing | Dashboard dapat diakses dosen |
| AC-17 | Report | Sembilan bagian wajib tersedia |
| AC-18 | AI Evidence | Bukti penggunaan AI tersedia |
| AC-19 | Demo | Alur proyek dapat dijelaskan |
| AC-20 | Git | Setiap fase memiliki commit dan push yang berhasil |

---

# 16. PROJECT RISKS & MITIGATION

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Tidak ada tanggal review | Tidak dapat membuat tren waktu | Hindari time-series KPI |
| Tidak ada customer_id | Tidak dapat menghitung churn | Fokus pada review dan produk |
| Rating imbalance | Model bias ke kelas mayoritas | Gunakan class weight dan PR-AUC |
| Sold berulang | Agregasi salah | Simpan sebagai atribut produk |
| Konflik product_id | Dimensi tidak konsisten | Profiling dan survivorship rules |
| ETL duplicate | KPI tidak valid | Idempotent load |
| Tableau connection error | Dashboard tidak berjalan | Uji koneksi lebih awal |
| Dashboard tidak dapat diakses | Demo terganggu | Uji publishing sejak awal |
| Waktu terbatas | Deliverable tidak lengkap | Prioritaskan alur end-to-end |
| Bukti AI hilang | Laporan tidak lengkap | Dokumentasikan setiap fase |
| Git push gagal | Perubahan belum tersimpan di remote | Diagnosis error sebelum melanjutkan fase |
| Konflik Git | Integrasi perubahan terganggu | Periksa branch dan lakukan integrasi dengan aman |

---

# 17. PROJECT CONSTRAINTS

Hal-hal yang wajib dipatuhi:

1. Gunakan dataset yang disediakan sebagai sumber utama.
2. Jangan mengarang informasi yang tidak tersedia.
3. Jangan membuat data tanggal atau pelanggan sintetis seolah-olah data asli.
4. Jangan menghitung sold dengan SUM pada level review.
5. Jangan menggunakan rating sebagai fitur prediksi negative_review.
6. Jangan hanya menggunakan accuracy untuk mengevaluasi model.
7. Jangan menyamakan prediksi dengan hasil aktual.
8. Jangan menghapus data negatif untuk memperbaiki KPI.
9. Jangan membuat dashboard berdasarkan data yang belum tervalidasi.
10. Jangan mengklaim proses ETL berhasil jika belum dijalankan di Pentaho.
11. Jangan mengklaim dashboard sudah online sebelum benar-benar dipublikasikan.
12. Semua hasil harus dapat ditelusuri ke sumber dan prosesnya.
13. Gunakan repository GitHub yang telah ditentukan sebagai repository utama.
14. Lakukan commit dan push setiap fase sebelum melanjutkan ke fase berikutnya.
15. Jangan melakukan force push tanpa alasan kuat dan persetujuan pengguna.
16. Jangan memasukkan credential, token, password, atau file sensitif ke repository.
17. Jangan menghapus perubahan pengguna yang belum di-commit.
18. Jangan melakukan commit terhadap file yang tidak relevan dengan proyek.

---

# 18. FINAL DELIVERABLES

Deliverables yang wajib tersedia:

| No | Deliverable | Format |
|---|---|---|
| 1 | PRD dan dokumentasi | MD |
| 2 | Dataset utama | CSV |
| 3 | Notebook EDA | IPYNB |
| 4 | Data Dictionary | MD |
| 5 | Star Schema Diagram | PNG / PDF / Mermaid |
| 6 | SQL DDL | SQL |
| 7 | Pentaho Transformations | KTR |
| 8 | Pentaho Job | KJB |
| 9 | ETL Logs | LOG / CSV |
| 10 | Modeling Notebook | IPYNB |
| 11 | Model Artifact | PKL / JOBLIB |
| 12 | Evaluation Report | MD / CSV |
| 13 | Prediction Table | MySQL |
| 14 | Tableau Workbook | TWB / TWBX |
| 15 | Dashboard Online | URL |
| 16 | Final Report | PDF |
| 17 | AI Evidence | HTML / URL |
| 18 | Demo Script | MD |
| 19 | GitHub Repository | URL |
| 20 | Git Commit History | Git |

---

# 19. FINAL PROJECT CHECKLIST

## Preparation

- [ ] PRD final.
- [ ] CSV tersedia.
- [ ] Supporting data ditetapkan.
- [ ] Git repository terhubung.
- [ ] Empat anggota terdaftar.
- [ ] PHASE 0 sudah di-commit dan di-push.

## EDA

- [ ] Data profiling.
- [ ] Missing values.
- [ ] Duplicate.
- [ ] Rating distribution.
- [ ] Category analysis.
- [ ] Product and shop analysis.
- [ ] Text analysis.
- [ ] PHASE 1 sudah di-commit dan di-push.

## Business Analysis

- [ ] Objective ditetapkan.
- [ ] BSC ditetapkan.
- [ ] KPI didefinisikan.
- [ ] Target KPI didokumentasikan.
- [ ] PHASE 2 sudah di-commit dan di-push.

## Data Warehouse

- [ ] Grain ditentukan.
- [ ] Star schema dibuat.
- [ ] ERD tersedia.
- [ ] DDL tersedia.
- [ ] Database berhasil dibuat.
- [ ] PHASE 3 sudah di-commit dan di-push.

## ETL

- [ ] Pentaho connection.
- [ ] Staging.
- [ ] Extract.
- [ ] Transform.
- [ ] Load dimensions.
- [ ] Load fact.
- [ ] Validation.
- [ ] Rerun test.
- [ ] PHASE 4 sudah di-commit dan di-push.

## KPI SQL

- [ ] KPI query tersedia.
- [ ] KPI views tersedia.
- [ ] Actual dan target tersedia.
- [ ] KPI status tersedia.
- [ ] Validasi terhadap EDA.
- [ ] PHASE 5 sudah di-commit dan di-push.

## Data Mining

- [ ] Target ditetapkan.
- [ ] Feature engineering.
- [ ] Data splitting.
- [ ] Baseline.
- [ ] Training.
- [ ] Evaluation.
- [ ] Model selection.
- [ ] Prediction storage.
- [ ] PHASE 6 sudah di-commit dan di-push.

## Tableau

- [ ] MySQL connection.
- [ ] Data model.
- [ ] Calculated fields.
- [ ] Executive Overview.
- [ ] Category Performance.
- [ ] Product & Shop Analysis.
- [ ] Predictive Insights.
- [ ] KPI status.
- [ ] Filters.
- [ ] Dashboard publishing.
- [ ] URL tested.
- [ ] PHASE 7 sudah di-commit dan di-push.

## Report

- [ ] Cover.
- [ ] BSC & KPI.
- [ ] Data Source & EDA.
- [ ] Star Schema.
- [ ] ETL.
- [ ] Data Mining.
- [ ] Tableau Dashboard.
- [ ] Team Responsibilities.
- [ ] AI Evidence.
- [ ] PHASE 8 sudah di-commit dan di-push.

## Final

- [ ] PDF final.
- [ ] Dashboard online.
- [ ] AI evidence.
- [ ] Demo script.
- [ ] Seluruh anggota siap demo.
- [ ] PHASE 9 sudah di-commit dan di-push.
- [ ] Repository GitHub sudah sinkron dengan versi final.

---

# 20. REFERENCES

1. farhamu. Tokopedia Product Reviews 2019. Hugging Face Dataset. https://huggingface.co/datasets/farhamu/tokopedia-product-reviews-2019
2. File `tokopedia-product-reviews-2019.csv` yang disediakan untuk tugas besar.
3. Instruksi Tugas Besar BBK3BAB3 – Data Warehouse dan Business Intelligence 2026.
4. GitHub Repository: https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git

---

**END OF PRODUCT REQUIREMENTS DOCUMENT**

Dokumen ini merupakan baseline utama pengembangan proyek. Setiap perubahan desain, KPI, struktur database, proses ETL, metode data mining, dan dashboard harus didokumentasikan agar implementasi tetap konsisten dan dapat dipertanggungjawabkan.

Setiap fase wajib melalui proses implementasi, pengujian, dokumentasi, commit, dan push ke repository GitHub sebelum fase berikutnya dimulai.
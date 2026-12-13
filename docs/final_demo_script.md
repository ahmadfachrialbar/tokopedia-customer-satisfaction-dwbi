# Naskah Demonstrasi Proyek (Final Demo Script)

**Total Estimasi Durasi:** ~12–15 Menit

| Bagian | Durasi | Aplikasi / File yang Dibuka | Narasi & Aktivitas Layar |
|---|---:|---|---|
| 1. Opening & Pengenalan | 0:45 | `README.md` | Perkenalan kelompok & judul: *Tokopedia Customer Satisfaction Analytics & Negative Review Prediction*. |
| 2. Business Problem | 0:45 | `report/academic_report.pdf` | Jelaskan tantangan mengevaluasi 40.607 ulasan produk secara manual untuk menemukan kategori & produk bermasalah. |
| 3. Project Objectives | 0:45 | `prd.md` | Sampaikan tujuan analitik *end-to-end* (DW, ETL, Data Mining, Tableau). |
| 4. Dataset & EDA | 1:30 | `notebooks/01_eda.ipynb`, `docs/images/` | Tunjukkan 40.607 baris, 5 kategori, temuan `sold` (`'2,9rb'`, `'broken'`), 682 HTML entities, dan *imbalance* 42,90:1. |
| 5. BSC & KPI | 1:00 | `docs/kpi_definition.md` | Jelaskan *Customer Perspective* dan 8 KPI (`KPI-01` s.d. `KPI-08`) beserta target akademiknya. |
| 6. DW Architecture | 0:45 | `prd.md` (Section 5) | Jelaskan alur CSV -> Pentaho -> MySQL -> Python ML -> Tableau. |
| 7. Star Schema | 1:00 | `docs/diagrams/star_schema.mmd` | Tunjukkan grain `fact_review` (1 baris/ulasan), 4 dimensi, `sold_count_snapshot` di `dim_product`, dan `fact_review_prediction`. |
| 8. ETL Process | 1:30 | `etl/jobs/run_tokopedia_dw.kjb` (Spoon / log) | Jelaskan 7 transformasi `.ktr`, SHA-256 `source_review_id`, dan bukti *rerun* idempoten (`etl_batch_log`). |
| 9. KPI Analysis (SQL) | 1:00 | MySQL (`127.0.0.1:3307`) | Jalankan `SELECT * FROM vw_kpi_summary;` dan `vw_kpi_by_category;` — sorot `handphone` (`4.3784`, `NOT ACHIEVED`). |
| 10. Data Mining | 1:00 | `notebooks/02_modeling.ipynb` | Jelaskan TF-IDF + OHE, *stratified split* 80/20, dan larangan memakai `rating` sebagai fitur. |
| 11. Prediction Results | 1:00 | `notebooks/03_model_evaluation.ipynb` | Bandingkan Dummy vs LogReg (`PR-AUC 0.4839`, `Recall 78.92%`) vs LinearSVC. |
| 12. Prediction -> MySQL | 0:45 | `src/modeling/predict_to_mysql.py`, MySQL | Tunjukkan `fact_review_prediction` (`40.607` baris, `2.208` diprediksi negatif, `0` orphan FK). |
| 13. Tableau Dashboard | 2:00 | Tableau Public / `.twbx` | Demo 4 halaman dashboard, filter global, parameter `pMinReviews`, dan daftar prioritas ulasan. |
| 14. Business Insights | 0:45 | Dashboard 2 & 4 | Rekomendasi audit penjual `handphone` dan pemanfaatan antrean prioritas QA. |
| 15. Conclusion | 0:30 | — | Ringkas pencapaian dan keterbatasan dataset (tanpa tanggal/customer_id), lalu tutup presentasi. |

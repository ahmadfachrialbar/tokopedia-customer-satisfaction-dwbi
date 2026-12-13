# Final Testing Report

**Environment:** Laragon MySQL `8.0.30` (`127.0.0.1:3307`), Pentaho PDI `10.2.0.0-222`, Python `3.12.3`

## 1. Automated Verification Matrix

| # | Component | Test Executed | Result | Actual Output |
|---|---|---|---|---|
| 1 | Source Dataset | CSV load & profiling (`notebooks/01_eda.ipynb`) | **PASSED** | `40,607` rows, `8` cols, `0` full duplicates |
| 2 | ETL Pipeline | Pentaho `Kitchen.bat` (`run_tokopedia_dw.kjb`) on `127.0.0.1:3307` | **PASSED** | `staging=40,607`, `fact=40,607`, `reject=0`, `status=SUCCESS` |
| 3 | ETL Idempotency | Rerun `Kitchen.bat` | **PASSED** | `0` duplicate inserts (`O=0` on rerun) |
| 4 | Star Schema & FK | `database/07_validation.sql` on `127.0.0.1:3307` | **PASSED** | `dim_shop=158`, `dim_category=5`, `dim_rating=5`, `dim_product=3,664`, `0` orphan FKs |
| 5 | KPI SQL Analysis | `vw_kpi_summary` vs `eda_metrics.json` | **PASSED** | All 8 KPIs match to 4 decimals (`KPI-01=4.6426`, `KPI-06=4.3784`) |
| 6 | Data Mining & Eval | `02_modeling.ipynb`, `03_model_evaluation.ipynb` | **PASSED** | `LogisticRegression` PR-AUC `0.4839`, Recall `0.7892`, ROC-AUC `0.9544` |
| 7 | Prediction Integration | `src/modeling/predict_to_mysql.py` on `127.0.0.1:3307` | **PASSED** | `40,607` rows in `fact_review_prediction`, `0` orphan FKs |
| 8 | Tableau Exports | CSV exports in `tableau/exports/` | **PASSED** | 5 CSVs (`40,607` rows in `tableau_reviews.csv`) |
| 9 | Academic Report | `academic_report.md`, `.docx`, `.pdf` | **PASSED (Draft)** | Generated; awaiting team NIMs, Tableau screenshots, AI links |
| 10 | Tableau Workbook & URL | `.twbx`, 4 PNG screenshots, Tableau Public URL | **PENDING** | Awaiting manual Tableau build by teammate |

# ETL Documentation & Mapping Specification

**Tool:** Pentaho Data Integration (Kettle 10.2.0.0-222)  
**Job:** `etl/jobs/run_tokopedia_dw.kjb`  
**Generator Script:** `src/etl_builder.py`

## 1. Transformation Mapping

| Step / Transformation | Source | Target | Key / Deduplication Strategy |
|---|---|---|---|
| `01_extract_staging.ktr` | `tokopedia-product-reviews-2019.csv` + `category_mapping.csv` | `staging_tokopedia_reviews`, `etl_reject_log` | Truncate-and-load staging; `FilterRows` routes invalid `rating` or NULL keys to `etl_reject_log`. |
| `02_load_dim_shop.ktr` | `staging_tokopedia_reviews` | `dim_shop` | `Insert / Update` on `shop_id` (`update_bypassed=Y`). |
| `03_load_dim_category.ktr` | `staging_tokopedia_reviews` | `dim_category` | `Insert / Update` on `category_name`. |
| `04_load_dim_rating.ktr` | Static SQL | `dim_rating` | `INSERT ... ON DUPLICATE KEY UPDATE` (1–5). |
| `05_load_dim_product.ktr` | `staging_tokopedia_reviews` | `dim_product` | Parses `sold` (`'2,9rb'` -> `2900`, `'broken'` -> `NULL`); `DBLookup` for `shop_key`, `category_key`; `Insert / Update` on `product_id`. |
| `06_load_fact_review.ktr` | `staging_tokopedia_reviews` | `fact_review` | Decodes HTML entities; computes SHA-256 `source_review_id`; `DBLookup` for 4 dimension keys; `Insert / Update` (`update_bypassed=Y`). |
| `07_data_quality_check.ktr` | Warehouse tables | `etl_batch_log` | Logs row counts, reject count, and orphan FK validation status. |

## 2. Idempotency & Rerun Verification

`Insert / Update` on unique business keys (`shop_id`, `category_name`, `product_id`, `source_review_id`) guarantees that rerunning `run_tokopedia_dw.kjb` produces **zero duplicate records**.

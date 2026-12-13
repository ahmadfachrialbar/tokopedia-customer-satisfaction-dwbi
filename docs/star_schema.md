# Star Schema & Data Warehouse Design

**Database:** `tokopedia_dw` (MySQL / MariaDB 10.6+, `utf8mb4_unicode_ci`)  
**ER Diagram:** `docs/diagrams/star_schema.mmd`

## 1. Fact Table Grain

> **Grain:** One row in `fact_review` represents **one valid product review** from `tokopedia-product-reviews-2019.csv`.

- `sold` is **not** stored as an additive measure on `fact_review` because it repeats across reviews of the same product; it is stored as `sold_count_snapshot` on `dim_product`.
- Since the source CSV has no native `review_id`, `source_review_id` is computed deterministically as `SHA2(CONCAT_WS('|', product_id, shop_id, rating, TRIM(text)), 256)` (verified in Phase 1 EDA: 0 duplicate `(product_id, shop_id, rating, text)` rows exist across all 40,607 records).

## 2. Business Key Conflict Check (From Phase 1 EDA)

Profiling of `product_id` (3,664 unique products) confirmed **0 conflicts** across `product_name`, `category`, `shop_id`, `product_url`, and `sold`. Therefore `UNIQUE (product_id)` on `dim_product` is safe and enforced.

## 3. Tables Overview

| Table | Type | Primary Key | Business Key / Unique Key | Purpose |
|---|---|---|---|---|
| `dim_shop` | Dimension | `shop_key` | `shop_id` | Unique Tokopedia shops (158) |
| `dim_category` | Dimension | `category_key` | `category_name` | Product categories + mapped standard taxonomy (5) |
| `dim_rating` | Dimension | `rating_key` | `rating_value` | Rating 1–5 lookup and sentiment flags |
| `dim_product` | Dimension | `product_key` | `product_id` | Product catalog & `sold_count_snapshot` (3,664) |
| `fact_review` | Fact | `review_key` | `source_review_id` | Valid customer reviews (40,607) |
| `fact_review_prediction` | Fact (ML) | `prediction_key` | `(review_key, model_version)` | Model predictions kept separate from actual ratings |
| `staging_tokopedia_reviews` | Staging | `staging_id` | — | Raw + cleaned staging landing table |
| `etl_batch_log` | Audit | `batch_id` | — | ETL execution tracking |
| `etl_reject_log` | Audit | `reject_id` | — | Rejected / invalid source records |

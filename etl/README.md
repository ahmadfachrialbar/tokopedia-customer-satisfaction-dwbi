# Pentaho Data Integration (ETL) Pipeline

## Overview

This directory contains the Pentaho Data Integration (PDI / Kettle 10.2) transformations and orchestration job that extract `data/raw/tokopedia-product-reviews-2019.csv` and `data/reference/category_mapping.csv`, clean and validate records, and load the `tokopedia_dw` star schema in MariaDB/MySQL.

## Structure

```text
etl/
├── transformations/
│   ├── 01_extract_staging.ktr      # Read CSVs, lookup category mapping, trim, filter valid/reject -> staging_tokopedia_reviews / etl_reject_log
│   ├── 02_load_dim_shop.ktr        # Upsert distinct shop_id -> dim_shop
│   ├── 03_load_dim_category.ktr    # Upsert distinct categories + standard mapping -> dim_category
│   ├── 04_load_dim_rating.ktr      # Idempotent seed/update -> dim_rating (1..5)
│   ├── 05_load_dim_product.ktr     # Parse sold ('rb' -> *1000, 'broken' -> NULL), lookup shop/category keys, upsert -> dim_product
│   ├── 06_load_fact_review.ktr     # Decode HTML entities, compute SHA-256 source_review_id, lookup all dimension keys, upsert -> fact_review
│   └── 07_data_quality_check.ktr   # Reconcile counts & FK integrity -> etl_batch_log
├── jobs/
│   └── run_tokopedia_dw.kjb        # Master orchestration job (01 -> 07)
├── logs/                           # Execution logs (gitignored)
└── README.md
```

## Parameters (No Hardcoded Credentials)

All `.ktr` and `.kjb` files use Kettle parameters:
- `DB_HOST` (default `127.0.0.1`)
- `DB_PORT` (default `3307`)
- `DB_NAME` (default `tokopedia_dw`)
- `DB_USER` (default `root`)
- `DB_PASSWORD` (default empty)

## Execution Command

```powershell
& "D:\pentaho\data-integration\Kitchen.bat" `
  -file="D:\SMT7\Data Warehouse\TugasBesar-Kelas07Reg02-Kelompok1\etl\jobs\run_tokopedia_dw.kjb" `
  -level=Basic `
  -logfile="D:\SMT7\Data Warehouse\TugasBesar-Kelas07Reg02-Kelompok1\etl\logs\etl_run.log"
```

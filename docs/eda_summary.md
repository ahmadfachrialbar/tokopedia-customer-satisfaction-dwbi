# Exploratory Data Analysis (EDA) Summary

**Source Notebook:** `notebooks/01_eda.ipynb`  
**Metrics Output:** `data/processed/eda_metrics.json`

## 1. Dataset Overview

| Metric | Value |
|---|---:|
| Total Rows | 40,607 |
| Total Columns | 8 |
| Duplicate Entire Rows | 0 |
| Duplicate `(product_id, shop_id, rating, text)` | 0 |
| Invalid Rating Rows (outside 1–5) | 0 |
| Unique Categories | 5 |
| Unique Products (`product_id`) | 3,664 |
| Unique Shops (`shop_id`) | 158 |
| Missing Values (`sold` only) | 14 |
| Empty / Whitespace-Only Review Text | 0 (100.00% completeness) |
| Reviews Containing HTML Entities | 682 (1.68%) |

## 2. Rating Distribution

| Rating | Count | Percentage | Sentiment Group |
|---:|---:|---:|---|
| 1 | 543 | 1.34% | Negative / Low |
| 2 | 382 | 0.94% | Negative / Low |
| 3 | 1,825 | 4.49% | Neutral / Low |
| 4 | 7,546 | 18.58% | Positive |
| 5 | 30,311 | 74.64% | Positive |
| **Total** | **40,607** | **100.00%** | — |

- **Average Rating:** `4.6426`
- **Positive Review Rate (Rating 4–5):** `93.23%` (37,857 reviews)
- **Negative Review Rate (Rating 1–2):** `2.28%` (925 reviews)
- **Low Rating Rate (Rating 1–3):** `6.77%` (2,750 reviews)
- **Class Imbalance (Non-Negative vs Negative):** `42.90 : 1` (39,682 vs 925)

## 3. Category Breakdown

| Category | Total Reviews | Avg Rating | Positive Rate (%) | Negative Rate (%) | Low Rating Rate (%) | Unique Products | Unique Shops |
|---|---:|---:|---:|---:|---:|---:|---:|
| `elektronik` | 15,897 | 4.7575 | 96.28% | 1.18% | 3.72% | 821 | 19 |
| `fashion` | 8,910 | 4.6745 | 93.64% | 2.17% | 6.36% | 1,520 | 46 |
| `olahraga` | 7,838 | 4.5797 | 92.66% | 1.21% | 7.34% | 542 | 6 |
| `handphone` | 6,136 | 4.3784 | 85.07% | 6.93% | 14.93% | 721 | 50 |
| `pertukangan` | 1,826 | 4.6435 | 94.52% | 1.31% | 5.48% | 60 | 38 |

## 4. Product, Shop & Text Statistics

- **Products with >= 1 Negative Review:** `453` of `3,664` (`12.36%`)
- **Review Text Length (characters):** min = `5`, 25% = `32`, median = `43`, mean = `55.37`, 75% = `63`, max = `1,274`.

## 5. Visualizations Generated

- `docs/images/01_rating_distribution.png`
- `docs/images/02_category_distribution.png`
- `docs/images/03_rating_by_category.png`
- `docs/images/05_review_count_by_product.png`
- `docs/images/06_review_text_length_distribution.png`

# Data Dictionary

**Dataset:** `data/raw/tokopedia-product-reviews-2019.csv`  
**Total Records:** 40,607  
**Total Columns:** 8  
**Grain:** One row per product review.

| # | Column Name | Raw Type | Nullable | Missing Count | Unique Values | Description | Cleaning / Transformation Rule |
|---|---|---|---|---:|---:|---|---|
| 1 | `text` | String (`object`) | No | 0 | 38,313 | Customer review text | Trim whitespace; decode HTML entities (682 rows affected); preserve negation & sentiment words for NLP. |
| 2 | `rating` | Integer (`int64`) | No | 0 | 5 (1–5) | Customer rating score (1 = lowest, 5 = highest) | Validate `rating BETWEEN 1 AND 5` (0 invalid rows found). Reject out-of-range rows in ETL. |
| 3 | `category` | String (`object`) | No | 0 | 5 | Product category (`elektronik`, `fashion`, `olahraga`, `handphone`, `pertukangan`) | Trim & lowercase; map to `standard_category` and `category_group` via `data/reference/category_mapping.csv`. |
| 4 | `product_name` | String (`object`) | No | 0 | 3,664 | Product display name | Trim whitespace; decode HTML entities if any. |
| 5 | `product_id` | Integer (`int64`) | No | 0 | 3,664 | Unique product identifier (Business Key) | 0 attribute conflicts across `product_name`, `category`, `shop_id`, `product_url`, `sold`. |
| 6 | `sold` | String (`object`) | Yes | 14 | — | Cumulative product sold count snapshot (contains Indonesian `'rb'` suffix e.g. `'2,9rb'` and `'broken'`) | Parse `'rb'` (`* 1000`, comma as decimal separator); set `'broken'` / non-parseable / empty to `NULL`. Store as `sold_count_snapshot` on `dim_product`; **never** `SUM()` at `fact_review` grain. |
| 7 | `shop_id` | Integer (`int64`) | No | 0 | 158 | Unique shop identifier (Business Key) | Store in `dim_shop`. No shop name/location available in source. |
| 8 | `product_url` | String (`object`) | No | 0 | 3,664 | Tokopedia product URL | Trim whitespace; store on `dim_product`. |

## Missing Attributes (Out of Scope)

The following attributes are **not** present in the dataset and must not be fabricated:
- `customer_id`, `transaction_id`, `order_date`, `review_date`, `product_price`, `transaction_value`.

# Balanced Scorecard & KPI Definition

## 1. Balanced Scorecard Perspective & Business Objective

- **BSC Perspective:** Customer Perspective  
- **Justification:** The dataset contains product-level customer ratings (1–5) and review texts across 5 product categories, enabling direct measurement of customer satisfaction and identification of dissatisfaction signals.
- **Business Objective:** Analyze and improve customer satisfaction based on Tokopedia product ratings and reviews by measuring satisfaction KPIs, identifying problematic categories and products, and predicting potential negative reviews.

> **Disclaimer:** All KPI targets below are **initial academic targets** defined in `prd.md` for project evaluation, **not** official Tokopedia internal benchmarks.

---

## 2. KPI Summary Matrix (Baseline from EDA)

| KPI ID | KPI Name | Formula | Target | Actual | Status |
|---|---|---|---|---|---|
| KPI-01 | Average Customer Rating | `AVG(rating)` | `>= 4.50` | `4.6426` | `ACHIEVED` |
| KPI-02 | Positive Review Rate | `COUNT(rating IN (4,5)) / COUNT(review) * 100%` | `>= 90.00%` | `93.23%` | `ACHIEVED` |
| KPI-03 | Negative Review Rate | `COUNT(rating IN (1,2)) / COUNT(review) * 100%` | `<= 3.00%` | `2.28%` | `ACHIEVED` |
| KPI-04 | Low Rating Rate | `COUNT(rating IN (1,2,3)) / COUNT(review) * 100%` | `<= 8.00%` | `6.77%` | `ACHIEVED` |
| KPI-05 | Total Review | `COUNT(review)` | `40,607` (Project Scope Baseline) | `40,607` | `ACHIEVED` (Contextual) |
| KPI-06 | Average Rating per Category | `AVG(rating)` per category | `>= 4.50` per category | `4.3784` – `4.7575` | `NOT ACHIEVED` (`handphone` = `4.3784`; 4 others `ACHIEVED`) |
| KPI-07 | Products with Negative Reviews Rate | `COUNT(DISTINCT product with rating 1–2) / COUNT(DISTINCT product) * 100%` | `<= 15.00%` | `12.36%` | `ACHIEVED` |
| KPI-08 | Review Text Completeness | `COUNT(non-empty text) / COUNT(review) * 100%` | `>= 98.00%` | `100.00%` | `ACHIEVED` |

---

## 3. Detailed KPI Specifications

### KPI-01: Average Customer Rating
- **Business Definition:** Overall mean rating score given by customers across all valid product reviews.
- **Formula:** `SUM(rating_value) / COUNT(review_key)`
- **Numerator:** Sum of `rating_value` (`188,521`)
- **Denominator:** Total valid reviews (`40,607`)
- **Target:** `>= 4.50` (Higher is Better)
- **Actual:** `4.6426` — **Status:** `ACHIEVED`
- **Data Source:** `fact_review` JOIN `dim_rating`
- **SQL Implementation:**
  ```sql
  SELECT ROUND(AVG(r.rating_value), 4) AS actual_value
  FROM fact_review f
  JOIN dim_rating r ON f.rating_key = r.rating_key;
  ```
- **Interpretation:** Overall customer satisfaction exceeds the `4.50` threshold, though category-level variance exists.

### KPI-02: Positive Review Rate
- **Business Definition:** Percentage of reviews with rating 4 or 5.
- **Formula:** `COUNT(rating_value >= 4) / COUNT(review_key) * 100`
- **Numerator:** Reviews with rating 4 or 5 (`37,857`)
- **Denominator:** Total valid reviews (`40,607`)
- **Target:** `>= 90.00%` (Higher is Better)
- **Actual:** `93.23%` (`93.2278%`) — **Status:** `ACHIEVED`
- **Data Source:** `fact_review` JOIN `dim_rating`
- **SQL Implementation:**
  ```sql
  SELECT ROUND(SUM(CASE WHEN r.is_positive = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 4) AS actual_value
  FROM fact_review f
  JOIN dim_rating r ON f.rating_key = r.rating_key;
  ```
- **Interpretation:** Over 93% of reviews are positive.

### KPI-03: Negative Review Rate
- **Business Definition:** Percentage of reviews with rating 1 or 2, representing explicit dissatisfaction.
- **Formula:** `COUNT(rating_value <= 2) / COUNT(review_key) * 100`
- **Numerator:** Reviews with rating 1 or 2 (`925`)
- **Denominator:** Total valid reviews (`40,607`)
- **Target:** `<= 3.00%` (Lower is Better)
- **Actual:** `2.28%` (`2.2779%`) — **Status:** `ACHIEVED`
- **Data Source:** `fact_review`
- **SQL Implementation:**
  ```sql
  SELECT ROUND(SUM(f.negative_review_flag) * 100.0 / COUNT(*), 4) AS actual_value
  FROM fact_review f;
  ```
- **Interpretation:** Overall negative rate is within target (`2.28% <= 3.00%`), but masks `handphone` (`6.93%`).

### KPI-04: Low Rating Rate
- **Business Definition:** Percentage of reviews with rating 1, 2, or 3 (dissatisfied + neutral/sub-optimal).
- **Formula:** `COUNT(rating_value <= 3) / COUNT(review_key) * 100`
- **Numerator:** Reviews with rating 1–3 (`2,750`)
- **Denominator:** Total valid reviews (`40,607`)
- **Target:** `<= 8.00%` (Lower is Better)
- **Actual:** `6.77%` (`6.7722%`) — **Status:** `ACHIEVED`
- **Data Source:** `fact_review`
- **SQL Implementation:**
  ```sql
  SELECT ROUND(SUM(f.low_rating_flag) * 100.0 / COUNT(*), 4) AS actual_value
  FROM fact_review f;
  ```
- **Interpretation:** Captures broader improvement opportunity beyond strictly negative (1–2) reviews.

### KPI-05: Total Review
- **Business Definition:** Total volume of valid customer reviews processed into the data warehouse.
- **Formula:** `COUNT(review_key)`
- **Numerator:** Valid reviews loaded (`40,607`)
- **Denominator:** N/A (Count)
- **Target:** `40,607` (Baseline dataset coverage)
- **Actual:** `40,607` — **Status:** `ACHIEVED` (Contextual volume metric)
- **Data Source:** `fact_review`
- **SQL Implementation:**
  ```sql
  SELECT COUNT(*) AS actual_value FROM fact_review;
  ```
- **Interpretation:** Volume indicator used as sample-size context for rate KPIs, not a direct satisfaction measure.

### KPI-06: Average Rating per Category
- **Business Definition:** Mean customer rating segmented by product category; every category is evaluated independently against the `>= 4.50` target.
- **Formula:** `AVG(rating_value)` grouped by `category_name`
- **Numerator:** Sum of `rating_value` per category
- **Denominator:** Total reviews per category
- **Target:** `>= 4.50` per category (Higher is Better)
- **Actual & Status by Category:**
  - `elektronik`: `4.7575` (`n = 15,897`) — `ACHIEVED`
  - `fashion`: `4.6745` (`n = 8,910`) — `ACHIEVED`
  - `pertukangan`: `4.6435` (`n = 1,826`) — `ACHIEVED`
  - `olahraga`: `4.5797` (`n = 7,838`) — `ACHIEVED`
  - `handphone`: `4.3784` (`n = 6,136`) — `NOT ACHIEVED`
- **Data Source:** `fact_review` JOIN `dim_category`, `dim_rating`
- **SQL Implementation:**
  ```sql
  SELECT c.category_name, COUNT(*) AS total_reviews, ROUND(AVG(r.rating_value), 4) AS actual_value,
         CASE WHEN AVG(r.rating_value) >= 4.50 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END AS status
  FROM fact_review f
  JOIN dim_category c ON f.category_key = c.category_key
  JOIN dim_rating r ON f.rating_key = r.rating_key
  GROUP BY c.category_name;
  ```
- **Interpretation:** `handphone` fails the `4.50` target and requires targeted category intervention.

### KPI-07: Products with Negative Reviews Rate
- **Business Definition:** Percentage of distinct products that have received at least one negative review (rating 1–2).
- **Formula:** `COUNT(DISTINCT product_key WHERE negative_review_flag = 1) / COUNT(DISTINCT product_key) * 100`
- **Numerator:** Products with >= 1 negative review (`453`)
- **Denominator:** Total distinct products (`3,664`)
- **Target:** `<= 15.00%` (Lower is Better)
- **Actual:** `12.36%` (`12.3635%`) — **Status:** `ACHIEVED`
- **Data Source:** `fact_review`
- **SQL Implementation:**
  ```sql
  SELECT ROUND(
      COUNT(DISTINCT CASE WHEN negative_review_flag = 1 THEN product_key END) * 100.0
      / COUNT(DISTINCT product_key), 4
  ) AS actual_value
  FROM fact_review;
  ```
- **Interpretation:** Product-level rankings must pair this indicator with review volume (minimum review threshold) to avoid over-penalizing products with 1 review.

### KPI-08: Review Text Completeness
- **Business Definition:** Percentage of reviews containing non-empty review text, ensuring data readiness for NLP classification.
- **Formula:** `COUNT(TRIM(review_text) <> '') / COUNT(review_key) * 100`
- **Numerator:** Non-empty review texts (`40,607`)
- **Denominator:** Total valid reviews (`40,607`)
- **Target:** `>= 98.00%` (Higher is Better)
- **Actual:** `100.00%` — **Status:** `ACHIEVED`
- **Data Source:** `fact_review`
- **SQL Implementation:**
  ```sql
  SELECT ROUND(SUM(CASE WHEN TRIM(review_text) <> '' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 4) AS actual_value
  FROM fact_review;
  ```
- **Interpretation:** All 40,607 reviews have non-empty text (minimum length 5 characters), fully supporting TF-IDF text modeling.

---

## 4. KPI Limitations

Due to dataset constraints (no `customer_id`, `transaction_id`, `order_date`, `review_date`, `product_price`, or `transaction_value`), time-series trends, customer churn, repeat purchase, and revenue/sales growth KPIs are explicitly excluded.

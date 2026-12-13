# EDA Key Findings & Data Quality Recommendations

## 1. Key Analytical Findings

1. **Overall Satisfaction Is High, Driven by 5-Star Reviews:**  
   74.64% of all reviews are 5-star (average rating `4.6426`, positive rate `93.23%`, negative rate `2.28%`).
2. **`handphone` Is the Primary Problem Category:**  
   `handphone` has an average rating of `4.3784` (the only category below `4.50`), a negative review rate of `6.93%` (more than 3x the overall rate of `2.28%` and above the `<= 3.0%` target), and a low-rating rate of `14.93%` (vs `<= 8.0%` target).
3. **Product-Level Negative Concentration:**  
   `453` out of `3,664` products (`12.36%`) have received at least one negative review (rating 1–2). Product-level rankings must apply a minimum review threshold so single-review products do not skew priority lists.
4. **Severe Class Imbalance for Data Mining:**  
   Negative reviews represent only `2.28%` (925 of 40,607) of the dataset (`42.90 : 1` ratio). Evaluation must rely on Precision, Recall, F1-score, PR-AUC, and Confusion Matrix rather than Accuracy alone, and training must use `class_weight='balanced'` with stratified splitting.

## 2. Data Quality Issues & Handling Decisions

| Issue | Observed Evidence | Handling Decision |
|---|---|---|
| `sold` stored as string with `'rb'` and `'broken'` | 14 NULLs; values like `'2,9rb'`, `'12rb'`, `'broken'` | Parse `'rb'` (`* 1000`, comma -> dot); map `'broken'` / invalid to `NULL`. Store on `dim_product.sold_count_snapshot` only. |
| HTML entities in `text` | 682 reviews (1.68%) contain `&...;` entities | Decode HTML entities (`html.unescape`) in ETL/preprocessing while keeping raw traceability. |
| `product_id` attribute consistency | 0 conflicts across `product_name`, `category`, `shop_id`, `product_url`, `sold` | Safe to use `product_id` as unique business key in `dim_product` for this snapshot. |
| Missing `review_id` in source | No native primary key for reviews | Generate deterministic `source_review_id` (SHA-256 hash) during ETL for idempotent upserts. |
| Missing `review_date` / `customer_id` | Not present in CSV | Strictly exclude time-series, churn, and customer-level KPIs. |

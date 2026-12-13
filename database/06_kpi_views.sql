USE tokopedia_dw;

-- ============================================================
-- 1. Executive KPI Summary View (KPI-01 through KPI-08)
-- ============================================================
CREATE OR REPLACE VIEW vw_kpi_summary AS
SELECT
    'KPI-01' AS kpi_id,
    'Average Customer Rating' AS kpi_name,
    ROUND(AVG(r.rating_value), 4) AS actual_value,
    4.5000 AS target_value,
    '>= 4.50' AS target_rule,
    CASE WHEN AVG(r.rating_value) >= 4.50 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END AS kpi_status,
    COUNT(*) AS sample_size
FROM fact_review f
JOIN dim_rating r ON f.rating_key = r.rating_key

UNION ALL
SELECT
    'KPI-02',
    'Positive Review Rate (%)',
    ROUND(SUM(CASE WHEN r.is_positive = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 4),
    90.0000,
    '>= 90.00%',
    CASE WHEN (SUM(CASE WHEN r.is_positive = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) >= 90.0 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END,
    COUNT(*)
FROM fact_review f
JOIN dim_rating r ON f.rating_key = r.rating_key

UNION ALL
SELECT
    'KPI-03',
    'Negative Review Rate (%)',
    ROUND(SUM(f.negative_review_flag) * 100.0 / COUNT(*), 4),
    3.0000,
    '<= 3.00%',
    CASE WHEN (SUM(f.negative_review_flag) * 100.0 / COUNT(*)) <= 3.0 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END,
    COUNT(*)
FROM fact_review f

UNION ALL
SELECT
    'KPI-04',
    'Low Rating Rate (%)',
    ROUND(SUM(f.low_rating_flag) * 100.0 / COUNT(*), 4),
    8.0000,
    '<= 8.00%',
    CASE WHEN (SUM(f.low_rating_flag) * 100.0 / COUNT(*)) <= 8.0 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END,
    COUNT(*)
FROM fact_review f

UNION ALL
SELECT
    'KPI-05',
    'Total Review',
    COUNT(*),
    40607.0000,
    'Baseline = 40,607',
    'ACHIEVED',
    COUNT(*)
FROM fact_review

UNION ALL
SELECT
    'KPI-06',
    'Average Rating per Category (Min Category)',
    ROUND(MIN(cat_avg.avg_rating), 4),
    4.5000,
    '>= 4.50 all categories',
    CASE WHEN MIN(cat_avg.avg_rating) >= 4.50 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END,
    (SELECT COUNT(*) FROM fact_review)
FROM (
    SELECT f2.category_key, AVG(r2.rating_value) AS avg_rating
    FROM fact_review f2
    JOIN dim_rating r2 ON f2.rating_key = r2.rating_key
    GROUP BY f2.category_key
) cat_avg

UNION ALL
SELECT
    'KPI-07',
    'Products with Negative Reviews Rate (%)',
    ROUND(
        COUNT(DISTINCT CASE WHEN negative_review_flag = 1 THEN product_key END) * 100.0
        / COUNT(DISTINCT product_key),
        4
    ),
    15.0000,
    '<= 15.00%',
    CASE WHEN (
        COUNT(DISTINCT CASE WHEN negative_review_flag = 1 THEN product_key END) * 100.0
        / COUNT(DISTINCT product_key)
    ) <= 15.0 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END,
    COUNT(DISTINCT product_key)
FROM fact_review

UNION ALL
SELECT
    'KPI-08',
    'Review Text Completeness (%)',
    ROUND(SUM(CASE WHEN TRIM(review_text) <> '' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 4),
    98.0000,
    '>= 98.00%',
    CASE WHEN (SUM(CASE WHEN TRIM(review_text) <> '' THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) >= 98.0 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END,
    COUNT(*)
FROM fact_review;

-- ============================================================
-- 2. Category Performance View (KPI-06 & Category Breakdown)
-- ============================================================
CREATE OR REPLACE VIEW vw_kpi_by_category AS
SELECT
    c.category_key,
    c.category_name,
    c.standard_category,
    c.category_group,
    COUNT(*) AS total_reviews,
    COUNT(DISTINCT f.product_key) AS unique_products,
    COUNT(DISTINCT f.shop_key) AS unique_shops,
    ROUND(AVG(r.rating_value), 4) AS avg_rating,
    ROUND(SUM(CASE WHEN r.is_positive = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 4) AS positive_review_rate_pct,
    ROUND(SUM(f.negative_review_flag) * 100.0 / COUNT(*), 4) AS negative_review_rate_pct,
    ROUND(SUM(f.low_rating_flag) * 100.0 / COUNT(*), 4) AS low_rating_rate_pct,
    CASE WHEN AVG(r.rating_value) >= 4.50 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END AS avg_rating_kpi_status,
    CASE WHEN (SUM(f.negative_review_flag) * 100.0 / COUNT(*)) <= 3.00 THEN 'ACHIEVED' ELSE 'NOT ACHIEVED' END AS negative_rate_kpi_status
FROM fact_review f
JOIN dim_category c ON f.category_key = c.category_key
JOIN dim_rating r ON f.rating_key = r.rating_key
GROUP BY c.category_key, c.category_name, c.standard_category, c.category_group;

-- ============================================================
-- 3. Product Performance View (with sold_count_snapshot)
-- ============================================================
CREATE OR REPLACE VIEW vw_kpi_by_product AS
SELECT
    p.product_key,
    p.product_id,
    p.product_name,
    p.product_url,
    c.category_name,
    s.shop_id,
    p.sold_count_snapshot,
    COUNT(*) AS total_reviews,
    ROUND(AVG(r.rating_value), 4) AS avg_rating,
    SUM(f.negative_review_flag) AS negative_reviews,
    ROUND(SUM(f.negative_review_flag) * 100.0 / COUNT(*), 4) AS negative_review_rate_pct,
    SUM(f.low_rating_flag) AS low_rating_reviews,
    ROUND(SUM(f.low_rating_flag) * 100.0 / COUNT(*), 4) AS low_rating_rate_pct
FROM fact_review f
JOIN dim_product p ON f.product_key = p.product_key
JOIN dim_category c ON f.category_key = c.category_key
JOIN dim_shop s ON f.shop_key = s.shop_key
JOIN dim_rating r ON f.rating_key = r.rating_key
GROUP BY p.product_key, p.product_id, p.product_name, p.product_url, c.category_name, s.shop_id, p.sold_count_snapshot;

-- ============================================================
-- 4. Shop Performance View
-- ============================================================
CREATE OR REPLACE VIEW vw_kpi_by_shop AS
SELECT
    s.shop_key,
    s.shop_id,
    COUNT(*) AS total_reviews,
    COUNT(DISTINCT f.product_key) AS unique_products,
    ROUND(AVG(r.rating_value), 4) AS avg_rating,
    SUM(f.negative_review_flag) AS negative_reviews,
    ROUND(SUM(f.negative_review_flag) * 100.0 / COUNT(*), 4) AS negative_review_rate_pct
FROM fact_review f
JOIN dim_shop s ON f.shop_key = s.shop_key
JOIN dim_rating r ON f.rating_key = r.rating_key
GROUP BY s.shop_key, s.shop_id;

-- ============================================================
-- 5. Tableau-Ready Star Schema Analytical View
-- ============================================================
CREATE OR REPLACE VIEW vw_tableau_reviews AS
SELECT
    f.review_key,
    f.source_review_id,
    p.product_key,
    p.product_id,
    p.product_name,
    p.product_url,
    p.sold_count_snapshot,
    s.shop_key,
    s.shop_id,
    c.category_key,
    c.category_name,
    c.standard_category,
    c.category_group,
    r.rating_key,
    r.rating_value,
    r.rating_label,
    r.is_positive,
    f.low_rating_flag,
    f.negative_review_flag,
    f.review_text,
    f.review_text_length,
    f.review_count,
    pred.model_version,
    pred.predicted_negative_flag,
    pred.negative_probability,
    pred.is_correct,
    pred.prediction_timestamp
FROM fact_review f
JOIN dim_product p ON f.product_key = p.product_key
JOIN dim_shop s ON f.shop_key = s.shop_key
JOIN dim_category c ON f.category_key = c.category_key
JOIN dim_rating r ON f.rating_key = r.rating_key
LEFT JOIN fact_review_prediction pred ON f.review_key = pred.review_key;

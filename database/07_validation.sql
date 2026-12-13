USE tokopedia_dw;

-- Schema & table existence check
SHOW TABLES;

-- Seed check on dim_rating
SELECT * FROM dim_rating ORDER BY rating_value;

-- Row count summary
SELECT 'dim_shop' AS table_name, COUNT(*) AS row_count FROM dim_shop
UNION ALL SELECT 'dim_category', COUNT(*) FROM dim_category
UNION ALL SELECT 'dim_rating', COUNT(*) FROM dim_rating
UNION ALL SELECT 'dim_product', COUNT(*) FROM dim_product
UNION ALL SELECT 'fact_review', COUNT(*) FROM fact_review
UNION ALL SELECT 'fact_review_prediction', COUNT(*) FROM fact_review_prediction
UNION ALL SELECT 'staging_tokopedia_reviews', COUNT(*) FROM staging_tokopedia_reviews;

-- Orphan FK checks (expected 0)
SELECT COUNT(*) AS orphan_product_fk
FROM fact_review f LEFT JOIN dim_product p ON f.product_key = p.product_key WHERE p.product_key IS NULL;

SELECT COUNT(*) AS orphan_shop_fk
FROM fact_review f LEFT JOIN dim_shop s ON f.shop_key = s.shop_key WHERE s.shop_key IS NULL;

SELECT COUNT(*) AS orphan_category_fk
FROM fact_review f LEFT JOIN dim_category c ON f.category_key = c.category_key WHERE c.category_key IS NULL;

SELECT COUNT(*) AS orphan_rating_fk
FROM fact_review f LEFT JOIN dim_rating r ON f.rating_key = r.rating_key WHERE r.rating_key IS NULL;

SELECT COUNT(*) AS duplicate_source_review_id
FROM (SELECT source_review_id FROM fact_review GROUP BY source_review_id HAVING COUNT(*) > 1) d;

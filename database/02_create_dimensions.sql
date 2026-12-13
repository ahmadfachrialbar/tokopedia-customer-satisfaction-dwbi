USE tokopedia_dw;

-- ============================================================
-- Staging & ETL Audit Tables
-- ============================================================
CREATE TABLE IF NOT EXISTS staging_tokopedia_reviews (
    staging_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    raw_text TEXT,
    clean_text TEXT,
    rating INT,
    category VARCHAR(100),
    standard_category VARCHAR(100),
    category_group VARCHAR(100),
    category_source VARCHAR(255),
    product_name VARCHAR(500),
    product_id BIGINT,
    raw_sold VARCHAR(100),
    sold_count_snapshot INT NULL,
    shop_id BIGINT,
    product_url VARCHAR(500),
    source_review_id CHAR(64),
    review_text_length INT,
    is_valid TINYINT(1) DEFAULT 1,
    reject_reason VARCHAR(255) NULL,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS etl_batch_log (
    batch_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    job_name VARCHAR(100) NOT NULL,
    status VARCHAR(30) NOT NULL,
    source_row_count INT DEFAULT 0,
    staging_row_count INT DEFAULT 0,
    valid_row_count INT DEFAULT 0,
    reject_row_count INT DEFAULT 0,
    fact_row_count INT DEFAULT 0,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    finished_at TIMESTAMP NULL,
    notes VARCHAR(500) NULL
);

CREATE TABLE IF NOT EXISTS etl_reject_log (
    reject_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    batch_id BIGINT NULL,
    raw_product_id VARCHAR(100),
    raw_shop_id VARCHAR(100),
    raw_rating VARCHAR(50),
    raw_category VARCHAR(100),
    raw_text TEXT,
    reject_reason VARCHAR(255) NOT NULL,
    rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- Dimension Tables
-- ============================================================
CREATE TABLE IF NOT EXISTS dim_shop (
    shop_key INT AUTO_INCREMENT PRIMARY KEY,
    shop_id BIGINT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_category (
    category_key INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    standard_category VARCHAR(100),
    category_group VARCHAR(100),
    category_source VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS dim_rating (
    rating_key TINYINT PRIMARY KEY,
    rating_value TINYINT NOT NULL UNIQUE,
    rating_label VARCHAR(50) NOT NULL,
    is_positive TINYINT(1) NOT NULL,
    is_low_rating TINYINT(1) NOT NULL,
    is_negative TINYINT(1) NOT NULL,
    CONSTRAINT chk_rating_value CHECK (rating_value BETWEEN 1 AND 5)
);

CREATE TABLE IF NOT EXISTS dim_product (
    product_key INT AUTO_INCREMENT PRIMARY KEY,
    product_id BIGINT NOT NULL UNIQUE,
    product_name VARCHAR(500) NOT NULL,
    product_url VARCHAR(500),
    shop_key INT NOT NULL,
    category_key INT NOT NULL,
    sold_count_snapshot INT NULL,
    CONSTRAINT fk_dim_product_shop FOREIGN KEY (shop_key) REFERENCES dim_shop(shop_key),
    CONSTRAINT fk_dim_product_category FOREIGN KEY (category_key) REFERENCES dim_category(category_key)
);

CREATE INDEX idx_dim_product_shop ON dim_product(shop_key);
CREATE INDEX idx_dim_product_category ON dim_product(category_key);

USE tokopedia_dw;

CREATE TABLE IF NOT EXISTS fact_review (
    review_key BIGINT AUTO_INCREMENT PRIMARY KEY,
    source_review_id CHAR(64) NOT NULL UNIQUE,
    product_key INT NOT NULL,
    shop_key INT NOT NULL,
    category_key INT NOT NULL,
    rating_key TINYINT NOT NULL,
    review_text TEXT NOT NULL,
    review_text_length INT NOT NULL,
    review_count TINYINT NOT NULL DEFAULT 1,
    low_rating_flag TINYINT(1) NOT NULL,
    negative_review_flag TINYINT(1) NOT NULL,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_fact_review_product FOREIGN KEY (product_key) REFERENCES dim_product(product_key),
    CONSTRAINT fk_fact_review_shop FOREIGN KEY (shop_key) REFERENCES dim_shop(shop_key),
    CONSTRAINT fk_fact_review_category FOREIGN KEY (category_key) REFERENCES dim_category(category_key),
    CONSTRAINT fk_fact_review_rating FOREIGN KEY (rating_key) REFERENCES dim_rating(rating_key)
);

CREATE INDEX idx_review_product ON fact_review(product_key);
CREATE INDEX idx_review_shop ON fact_review(shop_key);
CREATE INDEX idx_review_category ON fact_review(category_key);
CREATE INDEX idx_review_rating ON fact_review(rating_key);
CREATE INDEX idx_review_neg_flag ON fact_review(negative_review_flag);

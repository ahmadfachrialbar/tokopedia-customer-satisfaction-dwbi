USE tokopedia_dw;

CREATE TABLE IF NOT EXISTS fact_review_prediction (
    prediction_key BIGINT AUTO_INCREMENT PRIMARY KEY,
    review_key BIGINT NOT NULL,
    model_version VARCHAR(100) NOT NULL,
    predicted_negative_flag TINYINT(1) NOT NULL,
    negative_probability DECIMAL(6, 5) NULL,
    actual_negative_flag TINYINT(1) NOT NULL,
    is_correct TINYINT(1) NOT NULL,
    prediction_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_prediction_review_model UNIQUE (review_key, model_version),
    CONSTRAINT fk_prediction_review FOREIGN KEY (review_key) REFERENCES fact_review(review_key)
);

CREATE INDEX idx_pred_model_version ON fact_review_prediction(model_version);
CREATE INDEX idx_pred_flag ON fact_review_prediction(predicted_negative_flag);

USE tokopedia_dw;

INSERT INTO dim_rating (rating_key, rating_value, rating_label, is_positive, is_low_rating, is_negative)
VALUES
    (1, 1, 'Very Negative', 0, 1, 1),
    (2, 2, 'Negative',      0, 1, 1),
    (3, 3, 'Neutral',       0, 1, 0),
    (4, 4, 'Positive',      1, 0, 0),
    (5, 5, 'Very Positive', 1, 0, 0)
ON DUPLICATE KEY UPDATE
    rating_label = VALUES(rating_label),
    is_positive = VALUES(is_positive),
    is_low_rating = VALUES(is_low_rating),
    is_negative = VALUES(is_negative);

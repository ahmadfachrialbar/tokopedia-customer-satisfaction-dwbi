"""Score fact_review records using the trained classifier and upsert into fact_review_prediction."""
import os
import sys
from datetime import datetime
from pathlib import Path
import joblib
import pandas as pd
from sqlalchemy import create_engine, text

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
from src.preprocessing.text_cleaner import clean_review_text  # noqa: E402

MODEL_VERSION = "logreg_tfidf_cat_v1"


def get_engine():
    host = os.getenv("DB_HOST", "127.0.0.1")
    port = os.getenv("DB_PORT", "3307")
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    db_name = os.getenv("DB_NAME", "tokopedia_dw")
    return create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{db_name}?charset=utf8mb4")


def main():
    model_path = BASE_DIR / "models" / "artifacts" / "negative_review_classifier.joblib"
    model = joblib.load(model_path)
    engine = get_engine()

    query = """
    SELECT
        f.review_key,
        p.product_name,
        c.category_name,
        f.review_text,
        f.negative_review_flag AS actual_negative_flag
    FROM fact_review f
    JOIN dim_product p ON f.product_key = p.product_key
    JOIN dim_category c ON f.category_key = c.category_key
    ORDER BY f.review_key
    """
    df = pd.read_sql(query, engine)
    df["clean_text"] = df["review_text"].apply(clean_review_text)
    df["clean_product_name"] = df["product_name"].apply(clean_review_text)

    X = df[["clean_text", "category_name", "clean_product_name"]]
    preds = model.predict(X).astype(int)
    probs = model.predict_proba(X)[:, 1].round(5)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    records = [
        {
            "review_key": int(rk),
            "model_version": MODEL_VERSION,
            "predicted_negative_flag": int(pred),
            "negative_probability": float(prob),
            "actual_negative_flag": int(act),
            "is_correct": int(pred == act),
            "prediction_timestamp": now_str,
        }
        for rk, pred, prob, act in zip(df["review_key"], preds, probs, df["actual_negative_flag"])
    ]

    upsert_sql = text("""
        INSERT INTO fact_review_prediction
            (review_key, model_version, predicted_negative_flag, negative_probability, actual_negative_flag, is_correct, prediction_timestamp)
        VALUES
            (:review_key, :model_version, :predicted_negative_flag, :negative_probability, :actual_negative_flag, :is_correct, :prediction_timestamp)
        ON DUPLICATE KEY UPDATE
            predicted_negative_flag = VALUES(predicted_negative_flag),
            negative_probability = VALUES(negative_probability),
            actual_negative_flag = VALUES(actual_negative_flag),
            is_correct = VALUES(is_correct),
            prediction_timestamp = VALUES(prediction_timestamp)
    """)

    with engine.begin() as conn:
        for i in range(0, len(records), 2000):
            conn.execute(upsert_sql, records[i : i + 2000])

    print(f"Upserted {len(records)} prediction rows for model_version={MODEL_VERSION}")


if __name__ == "__main__":
    main()

# Data Mining Model Documentation — Negative Review Classification

**Notebooks:** `notebooks/02_modeling.ipynb`, `notebooks/03_model_evaluation.ipynb`  
**Preprocessing Module:** `src/preprocessing/text_cleaner.py`  
**Saved Artifact:** `models/artifacts/negative_review_classifier.joblib` (1.14 MB)

## 1. Problem Formulation & Leakage Prevention

- **Target:** `negative_review_flag` (`1` = Rating 1–2, `0` = Rating 3–5).
- **Features:** `review_text` (TF-IDF unigrams + bigrams, `min_df=2`, `max_features=25000`, `sublinear_tf=True`) and `category_name` (One-Hot Encoded).
- **Leakage Controls:** `rating` and its derivatives are strictly excluded from features. `ColumnTransformer` + `Pipeline` ensures TF-IDF and One-Hot Encoding are fit **only** on the 80% stratified training set (`random_state=42`).

## 2. Model Comparison (Held-Out 20% Stratified Test Set, n = 8,122)

| Model | Accuracy | Precision (Neg) | Recall (Neg) | F1 (Neg) | Macro F1 | PR-AUC | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| `DummyClassifier (most_frequent)` | 0.9772 | 0.0000 | 0.0000 | 0.0000 | 0.4942 | 0.0228 | 0.5000 |
| `LogisticRegression (balanced, text+cat)` | 0.9559 | 0.3140 | **0.7892** | 0.4492 | 0.7131 | **0.4839** | **0.9544** |
| `LogisticRegression (balanced, text+cat+prod)` | 0.9588 | 0.3188 | 0.7135 | 0.4407 | 0.7097 | 0.4761 | 0.9489 |
| `LinearSVC (balanced, text+cat)` | 0.9729 | **0.4314** | 0.5946 | **0.5000** | **0.7430** | 0.4622 | 0.9444 |

## 3. Selected Model & Evaluation

- **Selected Model:** `LogisticRegression (balanced, text+cat)` (version `logreg_tfidf_cat_v1`), chosen for highest **PR-AUC (0.4839)**, highest **Negative Recall (78.92%)** for catching dissatisfied reviews, and calibrated probability output (`predict_proba`) for priority ranking.
- **Confusion Matrix (Test Set, n = 8,122):** `TN = 7,618`, `FP = 319`, `FN = 39`, `TP = 146`.
- **Precision–Recall Trade-off:** Because negative reviews are only 2.28% of the dataset, `class_weight='balanced'` prioritizes Recall (catching 146 of 185 negative reviews) at the cost of 319 false positives (Precision 31.40%), which is appropriate for a quality-monitoring triage queue.
- **Unseen Product Generalization (`GroupShuffleSplit` on `product_id`, n = 9,057):** Precision = `0.3298`, Recall = `0.8557`, F1 = `0.4761`, PR-AUC = `0.5603`, ROC-AUC = `0.9637`.

## 4. Visual Artifacts

- `docs/images/07_confusion_matrix.png`
- `docs/images/08_pr_roc_curves.png`

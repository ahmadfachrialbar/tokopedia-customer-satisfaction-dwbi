# Tableau Dashboard Specification

**BSC Perspective:** Customer Perspective  
**Business Objective:** Analyze and improve customer satisfaction based on Tokopedia product ratings and reviews by measuring KPIs, identifying problematic categories and products, and predicting potential negative reviews.

## 1. Dashboard Overview (4 Pages)

### Dashboard 1: Executive Overview
- **Target Users:** Executive / Management.
- **KPI Cards (Top Banner):** Total Reviews (`40,607`), Average Rating (`4.6426`, `ACHIEVED`), Positive Review Rate (`93.23%`, `ACHIEVED`), Negative Review Rate (`2.28%`, `ACHIEVED`), Low Rating Rate (`6.77%`, `ACHIEVED`).
- **Visualizations:**
  - Rating Distribution (1–5 vertical bar chart with count & `%`).
  - Category Volume & KPI Status (horizontal bar chart colored by `KPI Status - Avg Rating`).
  - Executive Recommendations text card.
- **Expected Insight:** Overall KPIs meet targets, but aggregate averages conceal underperformance in `handphone`.

### Dashboard 2: Category Performance
- **Target Users:** Category Manager.
- **Visualizations:**
  - Average Rating by Category (horizontal bar + `4.50` reference line).
  - Negative Review Rate by Category (horizontal bar + `3.00%` reference line).
  - Low Rating Rate & Positive Review Rate by Category.
  - Category Scorecard Table (Reviews, Unique Products, Avg Rating, Negative Rate, KPI Status).
- **Expected Insight:** `handphone` (`4.3784` avg rating, `6.93%` negative rate, `14.93%` low rating rate) is `NOT ACHIEVED`; `elektronik`, `fashion`, `olahraga`, `pertukangan` are `ACHIEVED`.

### Dashboard 3: Product & Shop Analysis
- **Target Users:** Product Manager.
- **Parameter:** `pMinReviews` (default `10`) to prevent 1-review products from skewing rankings.
- **Visualizations:**
  - Top Products by Review Count.
  - Products with Highest Negative Review Rate (`COUNT([Review Key]) >= [pMinReviews]`).
  - Shop Performance (`shop_id`, total reviews, avg rating, negative rate).
  - Product & Review Detail Table with clickable `Product Url`.
- **Constraint:** Aggregate `sold_count_snapshot` using `AVG` or `MAX` at `product_id` level—never `SUM` at review level.

### Dashboard 4: Predictive Insights
- **Target Users:** Quality Monitoring Team.
- **KPI Cards:** Predicted Negative Reviews (`2,208`), Predicted Negative Rate (`5.44%`), Test Recall (`78.92%`), Test PR-AUC (`0.4839`).
- **Visualizations:**
  - Actual vs Predicted 2x2 Confusion Matrix heatmap.
  - Predicted Negative Reviews by Category.
  - Priority Review Triage Table (sorted by `negative_probability` descending, keeping `rating_value` separate from `predicted_negative_flag`).

## 2. Global Filters & Interactivity
- Filters: `Category Name`, `Product Name`, `Shop Id`, `Rating Value`, `Predicted Negative Flag`.
- Actions: Cross-filtering across sheets, hover tooltips with sample size `n`, drill-down from Category to Product.
- **Strict Constraint:** No time-series charts (no review date in dataset).

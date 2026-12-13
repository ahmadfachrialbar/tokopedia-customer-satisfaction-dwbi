# Tokopedia Customer Satisfaction Analytics & Negative Review Prediction

Tugas Besar **BBK3BAB3 – Data Warehouse dan Business Intelligence (2026)**  
Kelompok 1 – Kelas 07 Reg 02

## Project Overview

End-to-end Data Warehouse and Business Intelligence system analyzing Tokopedia product reviews (`tokopedia-product-reviews-2019.csv`) under the **Balanced Scorecard – Customer Perspective**.

- **Business Objective:** Analyze and improve customer satisfaction based on product ratings and customer reviews by measuring KPIs, identifying problematic categories and products, and predicting potential negative reviews.
- **Repository:** https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git

## Technology Stack

| Component | Technology |
|---|---|
| Dataset | `tokopedia-product-reviews-2019.csv` + `category_mapping.csv` |
| EDA & Modeling | Python 3.12, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn |
| Data Warehouse | Star Schema on MariaDB / MySQL (`tokopedia_dw`) |
| ETL | Pentaho Data Integration (PDI / Spoon, `.ktr` & `.kjb`) |
| BI Dashboard | Tableau (4 Dashboards: Executive, Category, Product & Shop, Predictive) |
| Version Control | Git & GitHub |

## Folder Structure

```text
.
├── prd.md
├── Instruksi Tugas Besar DWBI.pdf
├── Dataset tokopedia-product-reviews-2019.csv
├── README.md
├── .gitignore
├── data/
│   ├── raw/                 # Raw CSV dataset
│   ├── reference/           # Category mapping reference CSV
│   └── processed/           # Cleaned / exported datasets
├── notebooks/               # Jupyter notebooks (EDA, Modeling, Evaluation)
├── database/                # Modular MySQL/MariaDB DDL, KPI views, validation SQL
├── etl/                     # Pentaho PDI transformations (.ktr), jobs (.kjb), logs
├── src/                     # Modular Python scripts (preprocessing, modeling, evaluation)
├── models/                  # Trained model artifacts & evaluation metrics
├── tableau/                 # Tableau workbook specs, calculated fields, exports, screenshots
├── docs/                    # Technical documentation, diagrams, checklists, AI evidence
└── report/                  # Academic report draft & final PDF
```

## Documentation Index

- [Project Progress Tracker](docs/project_progress.md)
- [Environment Documentation](docs/environment.md)
- [Implementation Checklist](docs/implementation_checklist.md)
- [Product Requirements Document](prd.md)

# Implementation Checklist

## Phase 0 — Workspace Inspection & Project Initialization
- [x] Inspect workspace files (`prd.md`, `Instruksi Tugas Besar DWBI.pdf`, `Dataset tokopedia-product-reviews-2019.csv`)
- [x] Inspect Python, MySQL/MariaDB, Pentaho, Tableau, and Git environment
- [x] Initialize Git repository and configure remote `origin`
- [x] Create modular project folder structure
- [x] Create `README.md`, `.gitignore`, `docs/environment.md`, `docs/project_progress.md`
- [x] Commit and push Phase 0 to GitHub (`1d65c7c`)

## Phase 1 — Data Audit & EDA
- [x] Run `notebooks/01_eda.ipynb`
- [x] Generate EDA visualizations and `docs/data_dictionary.md`, `docs/eda_summary.md`, `docs/eda_findings.md`
- [x] Commit and push Phase 1 (`19f33c8`)

## Phase 2 — Business Analysis & KPI
- [x] Create `docs/kpi_definition.md` with 8 KPIs, targets, formulas, and actuals
- [x] Commit and push Phase 2 (`b47f926`)

## Phase 3 — Data Warehouse Design
- [x] Create `docs/star_schema.md`, `docs/diagrams/star_schema.mmd`, and modular DDL (`database/01`..`07`)
- [x] Execute DDL on MariaDB/MySQL and validate schema
- [x] Commit and push Phase 3 (`459ab24`)

## Phase 4 — Pentaho ETL Implementation
- [x] Create `.ktr` transformations and `.kjb` job in `etl/`
- [x] Test execution / idempotent rerun and document in `etl/README.md` and `docs/etl_documentation.md`
- [x] Commit and push Phase 4 (`23b18fb`)

## Phase 5 — KPI SQL Implementation
- [x] Implement `database/06_kpi_views.sql` and validate against EDA
- [x] Commit and push Phase 5 (`7d038a0`)

## Phase 6 — Data Mining Implementation
- [x] Implement `notebooks/02_modeling.ipynb` and `notebooks/03_model_evaluation.ipynb`
- [x] Train DummyClassifier, Logistic Regression, LinearSVC and save artifacts/metrics
- [x] Commit and push Phase 6 (`ef19c05`)

## Phase 7 — Prediction Integration
- [x] Populate `fact_review_prediction` in MySQL and validate FK/counts
- [ ] Commit and push Phase 7

## Phase 8 — Tableau Dashboard
- [ ] Create Tableau specifications, calculated fields, SQL exports, and publishing guide in `tableau/`
- [ ] Commit and push Phase 8

## Phase 9 — Report Documentation
- [ ] Draft `report/report_draft.md` and `docs/ai-evidence/README.md`
- [ ] Commit and push Phase 9

## Phase 10 — Final Testing & Demo
- [ ] Create `docs/test_plan.md`, `docs/final_checklist.md`, `docs/demo_script.md`
- [ ] Run end-to-end validation and final commit/push

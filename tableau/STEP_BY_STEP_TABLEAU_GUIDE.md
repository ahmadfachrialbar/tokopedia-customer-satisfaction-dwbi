# Panduan Langkah-demi-Langkah Menyelesaikan Dashboard Tableau

Workbook awal sudah disiapkan di:
`tableau/workbook/tokopedia_customer_satisfaction.twb`

Workbook tersebut sudah terhubung ke `tableau/exports/tableau_reviews.csv` (`40.607` baris) dan sudah memiliki **17 Calculated Fields**, parameter `pMinReviews` (`10`), **9 Worksheet**, dan **4 Dashboard**.

---

## Langkah 1 — Buka Workbook di Tableau Desktop
1. Buka **Tableau Desktop**.
2. Klik **File -> Open** dan pilih `tableau/workbook/tokopedia_customer_satisfaction.twb`.
3. Jika Tableau meminta lokasi file data, arahkan ke `tableau/exports/tableau_reviews.csv`.
4. *(Opsional — Jika ingin koneksi langsung ke MySQL Laragon port `3307`):*
   - Pastikan Laragon MySQL berjalan di port `3307`.
   - Klik **Data -> New Data Source -> MySQL** -> Server `127.0.0.1`, Port `3307`, Database `tokopedia_dw`, User `root`, tarik view `vw_tableau_reviews`.
   - Klik **Data -> Replace Data Source** dari `tableau_reviews` ke `vw_tableau_reviews`.

---

## Langkah 2 — Rapikan Worksheet (`1.1` s.d. `4.2`)

### Dashboard 1: `Executive Overview`
1. **Sheet `1.1 KPI Cards`:**
   - Tarik `Measure Names` ke **Columns**, `Measure Values` ke **Text**.
   - Sisakan hanya: `Total Reviews`, `Average Rating`, `Positive Review Rate`, `Negative Review Rate`, `Low Rating Rate`.
   - Format font besar (`18pt Bold`) agar tampil seperti kartu KPI eksekutif.
2. **Sheet `1.2 Rating Distribution`:**
   - Tarik `Total Reviews` ke **Label** dan klik kanan -> *Quick Table Calculation -> Percent of Total* (atau duplikat ke Label agar muncul angka + `%`).
   - Tarik `Rating Value` ke **Color** (Merah untuk 1–2, Kuning 3, Hijau 4–5).
3. **Sheet `1.3 Category Overview`:**
   - Sort descending berdasarkan `Total Reviews`.
   - Tarik `KPI Status - Avg Rating` ke **Color** (`ACHIEVED` = Biru/Hijau, `NOT ACHIEVED` = Merah untuk `handphone`).

### Dashboard 2: `Category Performance`
1. **Sheet `2.1 Avg Rating by Category`:**
   - Klik kanan sumbu X (`Average Rating`) -> **Add Reference Line** -> Constant `4.50`, beri label `"Target >= 4.50"`.
   - Tarik `KPI Status - Avg Rating` ke **Color**.
2. **Sheet `2.2 Negative Rate by Category`:**
   - Klik kanan sumbu X (`Negative Review Rate`) -> **Add Reference Line** -> Constant `0.03` (`3%`), beri label `"Target <= 3.0%"`.
   - Tarik `KPI Status - Negative Rate` ke **Color**.

### Dashboard 3: `Product & Shop Analysis`
1. **Sheet `3.1 Product Negative Ranking`:**
   - Tarik `Meets Min Review Threshold` ke **Filters** -> pilih **True** (agar produk dengan `< 10` ulasan tidak mendistorsi ranking).
   - Tarik `Total Reviews` ke **Label** agar konteks jumlah sampel terlihat.
   - Sort descending berdasarkan `Negative Review Rate`, tampilkan Top 15/20.
2. **Sheet `3.2 Shop Analysis`:**
   - Tambahkan `Average Rating` dan `Negative Review Rate` ke **Tooltip** / **Detail**.

### Dashboard 4: `Predictive Insights`
1. **Sheet `4.1 Confusion Matrix`:**
   - Tarik `Total Reviews` ke **Label** dan **Color** (Heatmap 2x2: `Negative Review Flag` vs `Predicted Negative Flag`).
2. **Sheet `4.2 Predicted Neg by Category`:**
   - Tarik `Predicted Negative Rate` ke **Label** agar muncul jumlah + persentase.
3. *(Tambahan opsional):* Buat 1 sheet baru **`4.3 Priority Review Triage`** dengan `Product Name`, `Category Name`, `Review Text`, `Negative Probability` (sort descending), dan `Rating Value` di kolom terpisah.

---

## Langkah 3 — Aktifkan Filter Global di Semua Dashboard
1. Pada **Executive Overview**, klik panah kecil di salah satu sheet -> **Filters** -> tampilkan `Category Name`, `Rating Value`, `Predicted Negative Flag`.
2. Klik panah kecil pada filter tersebut -> **Apply to Worksheets -> All Using This Data Source**.
3. Aktifkan ikon **Use as Filter** (corong) pada chart kategori agar klik kategori memfilter sheet lain.

---

## Langkah 4 — Simpan `.twbx`, Ambil Screenshot, & Publish
1. Klik **File -> Save As** -> pilih format **Tableau Packaged Workbook (`.twbx`)** -> simpan sebagai `tableau/workbook/tokopedia_customer_satisfaction.twbx`.
2. Export screenshot 4 dashboard (**Dashboard -> Export Image**) ke `tableau/screenshots/`:
   - `01_executive_overview.png`
   - `02_category_performance.png`
   - `03_product_shop_analysis.png`
   - `04_predictive_insights.png`
3. Klik **Server -> Tableau Public -> Save to Tableau Public** -> salin URL hasil publikasi -> uji buka URL di **Incognito**.
4. Kirimkan URL Tableau Public + 4 screenshot tersebut ke sini agar saya update `tableau_validation_report.md`, `report/academic_report.md/.docx/.pdf`, dan checklist final.

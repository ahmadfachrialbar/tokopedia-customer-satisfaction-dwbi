# Lampiran Bukti Penggunaan AI

Dokumen ini mencatat pemanfaatan AI selama pengerjaan Tugas Besar **BBK3BAB3 – Data Warehouse dan Business Intelligence 2026** sesuai ketentuan laporan.

## 1. Ringkasan Pemanfaatan AI per Tahap

| Tahap | Aktivitas yang Dibantu AI | Validasi oleh Tim |
|---|---|---|
| Phase 0–1 (Init & EDA) | Penyiapan struktur folder, notebook `01_eda.ipynb`, dan grafik EDA | Eksekusi ulang notebook dan verifikasi angka terhadap CSV (`40.607` baris) |
| Phase 2 (BSC & KPI) | Perumusan formula 8 KPI dan pemetaan status | Validasi kesesuaian rumus dengan kolom aktual dataset |
| Phase 3 (Star Schema) | Desain Star Schema dan modular MySQL DDL (`01`–`07`) | Eksekusi DDL di MySQL `8.0.30` dan uji *foreign key* (`0` orphan) |
| Phase 4 (Pentaho ETL) | Pembuatan transformasi `.ktr` dan job `.kjb` | Eksekusi langsung `Kitchen.bat` + uji *rerun* idempoten |
| Phase 5 (KPI SQL) | Penyusunan view `vw_kpi_summary` dan turunannya | Rekonsiliasi angka SQL dengan hasil EDA |
| Phase 6–7 (Data Mining) | Pembuatan pipeline TF-IDF, evaluasi metrik, dan script upsert MySQL | Verifikasi metrik test set & *GroupShuffleSplit* + uji row count `40.607` |
| Phase 8–10 (Docs & Demo) | Spesifikasi Tableau, draf laporan, *test plan*, dan naskah demo | Review manual oleh seluruh anggota kelompok |

## 2. Daftar Bukti Percakapan AI (Wajib Dilampirkan)

- **Link / Ekspor HTML Sesi AI:** `[PLACEHOLDER: Tempelkan link percakapan atau simpan file HTML hasil ekspor di folder docs/ai-evidence/]`

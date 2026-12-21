# Customer Experience (CX) Data Management Portfolio

End-to-end Customer Experience Data Management: Python Automation, PostgreSQL, and Looker Studio KPI Dashboard.

Proyek portofolio end-to-end yang mensimulasikan pengelolaan data operasional **Customer Experience** mulai dari validasi kualitas data, penyimpanan di database relasional (**PostgreSQL**), analisis KPI dengan **SQL**, hingga visualisasi dashboard.

## Tujuan Proyek
- Mengotomatisasi pembersihan dan validasi data tiket keluhan pelanggan menggunakan **Python**.
- Menyimpan dan mengelola data operasional secara terstruktur di **PostgreSQL**.
- Menghitung metrik utama CX: **CSAT**, **NPS**, **Ticket Volume**, **Resolution Time**, dan **SLA Compliance**.
- Menyediakan laporan performa tim dan individu untuk monitoring operasional.

## Alur Kerja (Architecture)
`Raw CSV` → `Python (Data Cleaning & SLA Validation)` → `PostgreSQL` → `SQL KPI Queries` → `Looker Studio Dashboard`

## Struktur Folder
- `data/` : Dataset mentah (`raw_cx_tickets.csv`) dan hasil validasi (`clean_cx_tickets.csv`).
- `scripts/` : Skrip Python untuk pembersihan data & klasifikasi SLA/NPS otomatis.
- `sql/` : Skema tabel PostgreSQL & query perhitungan KPI tim/individu.
- `images/` : Tangkapan layar dashboard (`dashboard_preview.png`).

## Metrik Utama (KPI)
| KPI | Deskripsi |
| :--- | :--- |
| **CSAT** | Rata-rata kepuasan pelanggan dari skala 1–5 |
| **NPS** | `% Promoter (9-10) - % Detractor (0-6)` |
| **SLA Compliance** | Persentase tiket yang diselesaikan sesuai target waktu prioritas |
| **Resolution Time** | Rata-rata waktu penyelesaian tiket (menit) |

## Cara Menjalankan
```bash
pip install -r requirements.txt
python scripts/automate_data_cleaning.py
```

## Dashboard Preview
![CX Dashboard Preview](images/dashboard_preview.png)

- **Live Dashboard:** [Lihat di Looker Studio](https://datastudio.google.com/reporting/263d5561-33a2-4500-a947-065ebe1fa710)

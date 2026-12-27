# Analisis Retensi Pelanggan & Segmentasi RFM E-Commerce

Proyek portofolio Data Analyst *end-to-end* yang menganalisis **1.067.371 baris transaksi** dari dataset **Online Retail II** (e-commerce berbasis di Inggris, Desember 2009 – Desember 2011) menggunakan **Python (`pandas`)**, **SQL (`SQLite`)**, dan **Power BI Desktop**.

![Tampilan Dashboard Power BI](powerbi/dashboard_overview.png)

---

## Masalah Bisnis
Bisnis ritel ini sangat bergantung pada pelanggan yang berbelanja berulang (*repeat buyers*), namun masih banyak pelanggan yang tidak kembali setelah pembelian pertama. Proyek ini bertujuan menjawab 4 pertanyaan utama:
1. Bagaimana tren *revenue* dan jumlah order setiap bulan (apakah ada pola musiman)?
2. Berapa persen pelanggan baru yang kembali berbelanja di bulan-bulan berikutnya (**Cohort Retention**)?
3. Bagaimana cara mengelompokkan pelanggan menggunakan **RFM (Recency, Frequency, Monetary)** agar budget promosi lebih tepat sasaran?
4. Apakah perilaku belanja pelanggan di Inggris (UK) berbeda dengan pasar internasional?

---

## Ringkasan Metrik Utama (Data Bersih)
- **Total Revenue:** **£17.374.804,25** (£17,37 juta)
- **Total Orders:** **36.969** transaksi unik
- **Total Pelanggan Unik:** **5.878** pelanggan
- **Average Order Value (AOV):** **£469,98** per order
- **Ringkasan Data Cleaning:** `1.067.371` baris mentah → **`779.425` baris bersih** (menghapus 243.007 baris tanpa `Customer ID`, duplikat persis, invoice retur/batal berawalan `'C'`, serta `Quantity` / `Price <= 0`).

---

## Temuan Utama (*Key Insights*)

### 1. Pola Musiman & Indikasi Pembeli Grosir (B2B) Internasional
- *Revenue* selalu mencapai puncak di bulan **November** menjelang musim liburan/Natal (**November 2010: £1.166.460,02**; **November 2011: £1.156.205,61**).
- **United Kingdom** mendominasi volume (5.350 pelanggan, AOV **£429,00**). Namun, beberapa negara internasional seperti **Netherlands** (22 pelanggan, AOV **£2.429,99**) dan **EIRE** (5 pelanggan, AOV **£1.087,43**) memiliki nilai belanja per transaksi yang sangat tinggi—mengindikasikan adanya pelanggan grosir/B2B.

### 2. Analisis Cohort Retention (SQL)
- Rata-rata retensi pelanggan berada di angka **21,17% pada Bulan ke-1 (`M+1`)**, **21,62% pada Bulan ke-3 (`M+3`)**, dan **17,82% pada Bulan ke-6 (`M+6`)**.
- Kelompok pelanggan paling awal (`2009-12`) menunjukkan tingkat loyalitas yang jauh lebih tinggi dibandingkan rata-rata (**35,29%** di M+1, **42,51%** di M+3, dan **50%** di M+11).

### 3. Segmentasi RFM (Efek Pareto)
| Segmen | Pelanggan | Rata-rata Recency (Hari) | Rata-rata Frequency | Total Revenue (£) | Porsi Revenue |
|---|---:|---:|---:|---:|---:|
| **Champions** | 1.297 | 20,0 | 17,1x | £11.859.591,49 | **68,26%** |
| **Loyal Customers** | 701 | 84,4 | 7,7x | £1.856.667,02 | 10,69% |
| **At Risk** | 824 | 369,1 | 4,9x | £1.589.384,31 | 9,15% |
| **Potential Loyalist** | 714 | 25,8 | 2,6x | £815.892,04 | 4,70% |
| **Hibernating / Lost** | 1.523 | 459,3 | 1,3x | £654.426,70 | 3,77% |
| **Need Attention** | 651 | 109,7 | 2,1x | £543.149,07 | 3,13% |
| **New Customers** | 168 | 29,7 | 1,0x | £55.693,62 | 0,32% |

---

## Rekomendasi Bisnis
1. **Pertahankan Segmen `Champions` (68,26% Revenue):** Berikan akses awal untuk stok musiman Natal (September–Oktober), keuntungan loyalitas berbasis volume belanja, serta layanan khusus bagi pelanggan grosir/B2B bernilai tinggi (seperti Netherlands dan EIRE).
2. **Prioritaskan `At Risk` untuk Kampanye *Win-Back* (£1,59 Juta Berisiko Hilang):** Fokuskan budget voucher promosi pada **824 pelanggan `At Risk`** yang terbukti sering belanja (rata-rata 4,9x order) namun sudah sekitar 1 tahun tidak kembali, dibandingkan segmen `Hibernating / Lost` (rata-rata hanya 1,3x order). Strategi ini memberikan peluang balik modal (ROI) promo yang lebih tinggi.
3. **Tingkatkan Konversi Pembelian Kedua (30 Hari Pertama):** Karena rata-rata retensi turun tajam ke **21,17%** pada bulan ke-1, buat pengingat otomatis (mis. voucher potongan atau gratis ongkir) dalam rentang 14–30 hari setelah transaksi pertama.

---

## Catatan & Keterbatasan Data
- **Customer ID Kosong:** 243.007 baris (~22,8%) tidak memiliki `Customer ID` dan dikeluarkan agar transaksi anonim tidak merusak perhitungan *Cohort Retention* dan skor *RFM*.
- **Bulan Terakhir Tidak Penuh:** Data berakhir pada **9 Desember 2011**, sehingga penurunan grafik di bulan `2011-12` (**£517.208,44**) mencerminkan transaksi 9 hari pertama saja, bukan penurunan kinerja 1 bulan penuh.
- **Kode Non-Produk:** Pada peringkat produk teratas masih terdapat kode administratif seperti `M` (`Manual`, £151.777,67) dan `POST` (`POSTAGE`, £124.648,04). Untuk analisis katalog produk fisik ke depan, kode ini disarankan untuk difilter.

---

## Tech Stack & Struktur Proyek
- **Python:** `pandas`, `pyarrow`, `openpyxl`, `matplotlib`
- **SQL:** `SQLite` (`CTE`, agregasi, pola `COUNT(DISTINCT)`)
- **BI & Visualisasi:** `Power BI Desktop` (DAX measures, palet warna kontras WCAG AA)

```text
ecommerce-retention-rfm/
├── data/
│   ├── raw/                        # File Excel asli UCI Online Retail II (diabaikan git)
│   ├── processed/                  # Hasil olahan Parquet/CSV (diabaikan git)
│   └── retail.db                   # Database SQLite lokal (diabaikan git)
├── notebooks/
│   ├── 01_profile_data.ipynb       # Audit data mentah & grafik anomali
│   ├── 02_clean_data.ipynb         # Tahapan cleaning & grafik penyusutan baris
│   ├── 03_eda_sql.ipynb            # Tren revenue bulanan & EDA negara/produk
│   ├── 04_cohort_retention.ipynb   # Heatmap Cohort Retention
│   └── 05_rfm_segmentation.ipynb   # Grafik jumlah pelanggan & revenue per segmen RFM
├── sql/
│   ├── 01_eda_queries.sql          # Query tren bulanan, AOV negara, & top produk
│   └── 02_cohort_retention.sql     # Query Cohort Retention bertahap dengan CTE
├── src/
│   ├── 01_profile_data.py          # Caching Parquet & profiling data
│   ├── 02_clean_data.py            # Cleaning data & muat ke SQLite
│   ├── 03_run_eda_sql.py           # Menjalankan query EDA SQL
│   ├── 04_run_cohort_sql.py        # Menjalankan query Cohort SQL & ekspor CSV
│   └── 05_rfm_segmentation.py      # Perhitungan skor RFM, segmentasi, & ekspor CSV
└── powerbi/
    └── dashboard_overview.png      # Screenshot final dashboard Power BI
```

---

## Cara Menjalankan Ulang (*Reproduce*)
1. Unduh dataset **Online Retail II** dari [UCI Machine Learning Repository (Dataset 502)](https://archive.ics.uci.edu/dataset/502/online+retail+ii), lalu letakkan file `online_retail_II.xlsx` di dalam folder `data/raw/`.
2. Jalankan *pipeline* secara berurutan:
   ```bash
   python src/01_profile_data.py
   python src/02_clean_data.py
   python src/03_run_eda_sql.py
   python src/04_run_cohort_sql.py
   python src/05_rfm_segmentation.py
   ```
3. Buka notebook `.ipynb` di folder `notebooks/` untuk melihat eksplorasi visual, atau impor file CSV dari `data/processed/` ke Power BI Desktop.

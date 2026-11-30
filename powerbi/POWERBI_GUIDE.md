# Panduan Dashboard Power BI — Opsi 1: Executive Single-Page (WCAG AA Accessible)

Panduan ini disusun untuk membangun dashboard **1 layar penuh (16:9)** bergaya bersih dengan standar aksesibilitas **`antislop-human` (WCAG AA)**.

---

## 1. Palet Warna & Standar Aksesibilitas (`antislop-human`)
Seluruh pasangan warna di bawah sudah diuji dengan `contrast-check.py` dan lulus **WCAG AA (>= 4.5:1)**:

| Elemen | Warna | Background | Rasio Kontras |
|---|---|---|---|
| Judul & Nilai KPI | `#0F172A` (Dark Slate) | `#FFFFFF` | **17.85:1** (PASS) |
| Label KPI & Sumbu Grafik | `#475569` (Slate) | `#FFFFFF` | **7.58:1** (PASS) |
| Grafik Garis & Bar Utama | `#1D4ED8` (Royal Blue) | `#FFFFFF` | **6.70:1** (PASS) |
| Aksen Positif / Champions | `#047857` (Deep Emerald) | `#FFFFFF` | **5.48:1** (PASS) |
| Sel Heatmap Gelap (Teks Putih) | `#FFFFFF` | `#1E3A8A` (Dark Navy) | **10.36:1** (PASS) |

**Aturan Tambahan (`antislop-human`):**
- **Jangan andalkan warna saja (*Color-Only Feedback*):** Selalu aktifkan **Data Labels** (angka langsung di bar/heatmap) dan judul/label teks yang jelas agar tetap terbaca oleh pengguna buta warna.
- **Batas & Slicer Jelas:** Beri border kartu/slicer minimal `#CBD5E1` atau `#475569` agar batas kontrol interaktif mudah ditemukan.
- **Urutan Fokus & Baca Alami:** Susun visual dari kiri-atas ke kanan-bawah (KPI → Slicer → Grafik Tren & RFM → Cohort Matrix).

---

## 2. Memuat Data (`Get Data`)
Buka **Power BI Desktop** → **Home** → **Get data** → **Text/CSV**, masukkan 3 file dari `data/processed/`:
1. `clean_transactions.csv`
2. `rfm_customers.csv`
3. `cohort_retention.csv`

---

## 3. Mengatur Relasi Tabel (`Model View`)
Di **Model view**, pastikan relasi berikut aktif:
- `clean_transactions[customer_id]` *(Many)* → `rfm_customers[customer_id]` *(One)*
- Biarkan `cohort_retention` berdiri sendiri.

---

## 4. Membuat 4 Measure DAX Dasar
Klik kanan tabel `clean_transactions` → **New measure**:

```dax
Total Revenue = SUM(clean_transactions[total_price])
```
```dax
Total Orders = DISTINCTCOUNT(clean_transactions[invoice_no])
```
```dax
Total Customers = DISTINCTCOUNT(clean_transactions[customer_id])
```
```dax
Avg Order Value = DIVIDE([Total Revenue], [Total Orders], 0)
```

---

## 5. Tata Letak Opsi 1 (1 Layar 16:9)
1. **Header (Baris Atas, ~12% tinggi):**
   - Judul: *"E-Commerce Customer Retention & RFM Analysis"* (`#0F172A`, bold).
   - 2 **Slicer** di kanan atas: `rfm_customers[segment]` dan `clean_transactions[country]` (mode *Dropdown*).
2. **4 KPI Cards (Baris ke-2, ~15% tinggi):**
   - `Total Revenue`, `Total Orders`, `Total Customers`, `Avg Order Value` (aktifkan border tipis + judul label `#475569`).
3. **Tengah (Baris ke-3, ~35% tinggi — 2 kolom 50% : 50%):**
   - **Kiri (Line Chart):** `invoice_month` (X) vs `Total Revenue` (Y), warna garis `#1D4ED8`, aktifkan *Markers*.
   - **Kanan (Horizontal Bar Chart):** `rfm_customers[segment]` (Y) vs `Total Revenue` (X), warna `#047857`, aktifkan **Data Labels**.
4. **Bawah (Baris ke-4, ~38% tinggi — 100% lebar):**
   - **Matrix (Cohort Heatmap):**
     - **Rows:** `cohort_retention[cohort_month]`
     - **Columns:** `cohort_retention[cohort_index]`
     - **Values:** `Average of retention_rate`
     - **Conditional Formatting → Background color:** Min `#EFF6FF` → Max `#1E3A8A` (dan atur *Font color* otomatis atau `#0F172A` untuk nilai kecil, `#FFFFFF` untuk nilai besar).

---

## 6. Simpan
Simpan ke `powerbi/ecommerce_retention_rfm.pbix` dan ambil screenshot untuk `README.md`.

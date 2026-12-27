# E-Commerce Customer Retention & RFM Analysis

End-to-end Data Analyst portfolio project analyzing **1,067,371 transaction rows** from the **Online Retail II** dataset (UK-based e-commerce, Dec 2009 – Dec 2011) using **Python (`pandas`)**, **SQL (`SQLite`)**, and **Power BI Desktop**.

![Power BI Dashboard Overview](powerbi/dashboard_overview.png)

---

## Business Problem
The retailer relies heavily on repeat buyers, yet a large share of customers drop off after their first purchase. This project answers:
1. How do monthly revenue and order trends evolve over time (seasonality)?
2. What percentage of new customers return in subsequent months (**Cohort Retention**)?
3. How can customers be segmented using **RFM (Recency, Frequency, Monetary)** to prioritize marketing budget?
4. How does ordering behavior differ between the UK and international markets?

---

## Key Metrics (Cleaned Data)
- **Total Revenue:** **£17,374,804.25** (£17.37M)
- **Total Orders:** **36,969**
- **Unique Customers:** **5,878**
- **Average Order Value (AOV):** **£469.98**
- **Data Cleaning Summary:** `1,067,371` raw rows → **`779,425` clean rows** (removed 243,007 rows with missing `Customer ID`, exact duplicates, cancellation invoices starting with `'C'`, and non-positive `Quantity`/`Price`).

---

## Key Insights

### 1. Strong Seasonality & B2B International Outliers
- Revenue consistently peaks every **November** ahead of the holiday season (**Nov 2010: £1,166,460.02**; **Nov 2011: £1,156,205.61**).
- While the **UK** drives volume (5,350 customers, AOV **£429.00**), international markets like **Netherlands** (22 customers, AOV **£2,429.99**) and **EIRE** (5 customers, AOV **£1,087.43**) show strong wholesale/B2B purchasing behavior.

### 2. Cohort Retention Findings (SQL)
- Average retention sits at **21.17% in Month+1**, **21.62% in Month+3**, and **17.82% in Month+6**.
- The earliest cohort (`2009-12`) demonstrates exceptionally high loyalty (**35.29%** at M+1, **42.51%** at M+3, and **50%** at M+11).

### 3. RFM Segmentation (Pareto Effect)
| Segment | Customers | Avg Recency (Days) | Avg Frequency | Total Revenue (£) | Revenue Share |
|---|---:|---:|---:|---:|---:|
| **Champions** | 1,297 | 20.0 | 17.1x | £11,859,591.49 | **68.26%** |
| **Loyal Customers** | 701 | 84.4 | 7.7x | £1,856,667.02 | 10.69% |
| **At Risk** | 824 | 369.1 | 4.9x | £1,589,384.31 | 9.15% |
| **Potential Loyalist** | 714 | 25.8 | 2.6x | £815,892.04 | 4.70% |
| **Hibernating / Lost** | 1,523 | 459.3 | 1.3x | £654,426.70 | 3.77% |
| **Need Attention** | 651 | 109.7 | 2.1x | £543,149.07 | 3.13% |
| **New Customers** | 168 | 29.7 | 1.0x | £55,693.62 | 0.32% |

---

## Business Recommendations
1. **Protect `Champions` (68.26% of Revenue):** Offer early access to seasonal holiday inventory (Sep–Oct), volume-based loyalty perks, and dedicated B2B support for high-AOV wholesale accounts (Netherlands, EIRE).
2. **Target `At Risk` for Win-Back Campaigns (£1.59M Revenue at Stake):** Prioritize marketing voucher spend on the **824 `At Risk` customers** (proven repeat buyers averaging 4.9 orders) rather than `Hibernating / Lost` (averaging 1.3 orders), maximizing promo ROI.
3. **Improve First-to-Second Purchase Conversion:** Because average retention drops sharply to **21.17%** at Month+1, launch an automated follow-up offer (e.g., free shipping or repeat-order discount) within 14–30 days after a customer's first purchase.

---

## Data Notes & Limitations
- **Missing Customer IDs:** 243,007 rows (~22.8%) lacked a `Customer ID` and were excluded specifically so guest transactions do not distort customer-level Cohort and RFM metrics.
- **Partial Final Month:** Data ends on **December 9, 2011**, so the visible drop in `2011-12` (**£517,208.44**) reflects a 9-day window rather than a full-month decline.
- **Non-Product Codes:** Top revenue rows include `M` (`Manual`, £151,777.67) and `POST` (`POSTAGE`, £124,648.04). Product-level merchandising analysis should filter out these administrative codes.

---

## Tech Stack & Project Structure
- **Python:** `pandas`, `pyarrow`, `openpyxl`, `matplotlib`
- **SQL:** `SQLite` (`CTE`, aggregations, `DISTINCTCOUNT` patterns)
- **BI & Visualization:** `Power BI Desktop` (DAX measures, WCAG AA contrast palette)

```text
ecommerce-retention-rfm/
├── data/
│   ├── raw/                        # Original UCI Online Retail II Excel (gitignored)
│   ├── processed/                  # Cleaned Parquet/CSV exports (gitignored)
│   └── retail.db                   # Local SQLite database (gitignored)
├── notebooks/
│   ├── 01_profile_data.ipynb       # Raw data audit & anomaly charts
│   ├── 02_clean_data.ipynb         # Step-by-step cleaning & row drop chart
│   ├── 03_eda_sql.ipynb            # Monthly revenue trend & country/product EDA
│   ├── 04_cohort_retention.ipynb   # Cohort retention heatmap
│   └── 05_rfm_segmentation.ipynb   # RFM customer count & revenue charts
├── sql/
│   ├── 01_eda_queries.sql          # Monthly, country AOV, and product queries
│   └── 02_cohort_retention.sql     # Multi-step CTE cohort retention query
├── src/
│   ├── 01_profile_data.py          # Parquet caching & profiling script
│   ├── 02_clean_data.py            # Data cleaning & SQLite loader
│   ├── 03_run_eda_sql.py           # Runs EDA SQL queries
│   ├── 04_run_cohort_sql.py        # Runs Cohort SQL & exports CSV
│   └── 05_rfm_segmentation.py      # RFM scoring, segmentation & CSV export
└── powerbi/
    └── dashboard_overview.png      # Final Power BI dashboard screenshot
```

---

## How to Reproduce
1. Download **Online Retail II** from the [UCI Machine Learning Repository (Dataset 502)](https://archive.ics.uci.edu/dataset/502/online+retail+ii) and place `online_retail_II.xlsx` into `data/raw/`.
2. Run the pipeline in order:
   ```bash
   python src/01_profile_data.py
   python src/02_clean_data.py
   python src/03_run_eda_sql.py
   python src/04_run_cohort_sql.py
   python src/05_rfm_segmentation.py
   ```
3. Explore the `.ipynb` notebooks in `notebooks/` or load the generated CSVs in `data/processed/` into Power BI Desktop.

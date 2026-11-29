from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
RAW_PARQUET = PROCESSED_DIR / "raw_combined.parquet"
CLEAN_PARQUET = PROCESSED_DIR / "clean_transactions.parquet"
CLEAN_CSV = PROCESSED_DIR / "clean_transactions.csv"
DB_PATH = BASE_DIR / "data" / "retail.db"


def clean_transactions() -> None:
    df = pd.read_parquet(RAW_PARQUET)
    counts = [("Data Mentah", len(df))]

    # 1. Buang Customer ID kosong, lalu ubah ke int agar tidak ada '.0'
    df = df.dropna(subset=["Customer ID"]).copy()
    df["Customer ID"] = df["Customer ID"].astype("int64")
    counts.append(("Hapus Customer ID Kosong", len(df)))

    # 2. Hapus duplikat persis
    df = df.drop_duplicates().copy()
    counts.append(("Hapus Duplikat", len(df)))

    # 3. Keluarkan invoice retur/batal ('C') serta Quantity/Price <= 0
    df = df[~df["Invoice"].str.startswith("C")].copy()
    counts.append(("Hapus Retur (C)", len(df)))

    df = df[(df["Quantity"] > 0) & (df["Price"] > 0)].copy()
    counts.append(("Filter Qty & Price > 0", len(df)))

    # 4. Feature engineering & rapikan nama kolom ke snake_case untuk SQL
    df["total_price"] = (df["Quantity"] * df["Price"]).round(2)
    df["invoice_month"] = df["InvoiceDate"].dt.strftime("%Y-%m")

    df = df.rename(columns={
        "Invoice": "invoice_no",
        "StockCode": "stock_code",
        "Description": "description",
        "Quantity": "quantity",
        "InvoiceDate": "invoice_date",
        "Price": "price",
        "Customer ID": "customer_id",
        "Country": "country",
    })

    print("--- Ringkasan Penyusutan Baris (Data Cleaning) ---")
    for stage, n in counts:
        print(f"  {stage:26s}: {n:,} baris")

    # 5. Simpan ke Parquet, CSV, dan SQLite
    df.to_parquet(CLEAN_PARQUET, index=False)
    df.to_csv(CLEAN_CSV, index=False)

    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("transactions", conn, if_exists="replace", index=False)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_cust ON transactions(customer_id);")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_month ON transactions(invoice_month);")

    print(f"\nSelesai! Data bersih tersimpan di:\n  - {CLEAN_PARQUET}\n  - {CLEAN_CSV}\n  - {DB_PATH} (tabel: transactions)")
    print(f"Unique Customer ID bersih: {df['customer_id'].nunique():,}")
    print(f"Total Revenue bersih     : £{df['total_price'].sum():,.2f}")


if __name__ == "__main__":
    clean_transactions()

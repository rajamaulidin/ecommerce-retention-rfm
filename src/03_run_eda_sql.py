from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "data" / "retail.db"
SQL_FILE = BASE_DIR / "sql" / "01_eda_queries.sql"


def run_eda_queries() -> None:
    sql_text = SQL_FILE.read_text(encoding="utf-8")
    # Pisahkan query berdasarkan ';' dan buang blok kosong
    queries = [q.strip() for q in sql_text.split(";") if q.strip()]

    titles = [
        "1. Tren Bulanan (5 Bulan Awal & 5 Bulan Akhir)",
        "2. Top 10 Negara berdasarkan Revenue & AOV",
        "3. Top 10 Produk berdasarkan Revenue",
    ]

    with sqlite3.connect(DB_PATH) as conn:
        for idx, query in enumerate(queries):
            print(f"\n=== {titles[idx]} ===")
            df = pd.read_sql_query(query, conn)
            if idx == 0:
                print(df.head(5).to_string(index=False))
                print("...")
                print(df.tail(5).to_string(index=False))
                peak = df.loc[df["total_revenue"].idxmax()]
                print(f"-> Puncak Revenue: {peak['invoice_month']} (£{peak['total_revenue']:,.2f}, {int(peak['total_orders']):,} orders)")
            else:
                print(df.to_string(index=False))


if __name__ == "__main__":
    run_eda_queries()

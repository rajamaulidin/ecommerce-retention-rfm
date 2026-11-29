from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "data" / "retail.db"
SQL_FILE = BASE_DIR / "sql" / "02_cohort_retention.sql"
OUT_CSV = BASE_DIR / "data" / "processed" / "cohort_retention.csv"


def run_cohort() -> None:
    query = SQL_FILE.read_text(encoding="utf-8")
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(query, conn)

    df.to_csv(OUT_CSV, index=False)

    # Pivot menjadi matriks agar mudah dibaca (tampilkan 6 cohort awal & index 0..6)
    matrix = df.pivot(index="cohort_month", columns="cohort_index", values="retention_rate")
    print("=== Matriks Cohort Retention (%) — 8 Cohort Awal, Bulan 0 s.d. 6 ===")
    print(matrix.iloc[:8, :7].to_string())

    avg_m1 = df[df["cohort_index"] == 1]["retention_rate"].mean()
    avg_m3 = df[df["cohort_index"] == 3]["retention_rate"].mean()
    avg_m6 = df[df["cohort_index"] == 6]["retention_rate"].mean()
    print(f"\nRata-rata Retention Bulan ke-1: {avg_m1:.2f}%")
    print(f"Rata-rata Retention Bulan ke-3: {avg_m3:.2f}%")
    print(f"Rata-rata Retention Bulan ke-6: {avg_m6:.2f}%")
    print(f"Tersimpan ke: {OUT_CSV}")


if __name__ == "__main__":
    run_cohort()

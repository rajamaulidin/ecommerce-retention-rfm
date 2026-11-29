from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "online_retail_II.xlsx"
CACHE_FILE = BASE_DIR / "data" / "processed" / "raw_combined.parquet"


def load_raw_with_cache() -> pd.DataFrame:
    if CACHE_FILE.exists():
        print("Memuat dari cache Parquet (cepat)...")
        return pd.read_parquet(CACHE_FILE)

    print("Membaca Excel pertama kali & membuat cache Parquet...")
    excel = pd.ExcelFile(RAW_FILE)
    frames = [pd.read_excel(excel, sheet_name=s) for s in excel.sheet_names]
    df = pd.concat(frames, ignore_index=True)

    # Normalisasi kolom teks campuran agar kompatibel dengan Parquet
    for col in ("Invoice", "StockCode", "Description"):
        df[col] = df[col].astype(str)

    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(CACHE_FILE, index=False)
    return df


def profile_dataset() -> None:
    df = load_raw_with_cache()
    print(f"Total data: {df.shape[0]:,} baris, {df.shape[1]} kolom")

    print("\n--- 10 Baris Awal ---")
    print(df.head(10).to_string())

    anomalies = {
        "Customer ID Kosong": int(df["Customer ID"].isnull().sum()),
        "Duplikat Persis": int(df.duplicated().sum()),
        "Invoice Retur (C)": int(df["Invoice"].str.startswith("C").sum()),
        "Quantity <= 0": int((df["Quantity"] <= 0).sum()),
        "Price <= 0": int((df["Price"] <= 0).sum()),
    }
    print("\n--- Ringkasan Anomali ---")
    for k, v in anomalies.items():
        print(f"  {k:22s}: {v:,}")


if __name__ == "__main__":
    profile_dataset()

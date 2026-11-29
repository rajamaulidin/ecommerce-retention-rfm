from pathlib import Path
import pandas as pd

RAW_FILE = Path(__file__).resolve().parents[1] / "data" / "raw" / "online_retail_II.xlsx"


def profile_dataset() -> None:
    excel = pd.ExcelFile(RAW_FILE)
    print("Sheets ditemukan:", excel.sheet_names)

    frames = []
    for sheet in excel.sheet_names:
        part = pd.read_excel(excel, sheet_name=sheet)
        print(f"  - {sheet}: {part.shape[0]:,} baris, {part.shape[1]} kolom")
        frames.append(part)

    df = pd.concat(frames, ignore_index=True)
    print(f"\nTotal gabungan: {df.shape[0]:,} baris, {df.shape[1]} kolom")

    print("\n--- Tipe Data ---")
    print(df.dtypes)

    print("\n--- Missing Values (Kosong) ---")
    print(df.isnull().sum())

    print(f"\n--- Duplikat Persis ---: {df.duplicated().sum():,} baris")

    # Cek anomali transaksi
    inv_str = df["Invoice"].astype(str)
    cancellations = inv_str.str.startswith("C").sum()
    qty_non_pos = (df["Quantity"] <= 0).sum()
    price_non_pos = (df["Price"] <= 0).sum()

    print("\n--- Anomali Transaksi ---")
    print(f"Invoice diawali 'C' (retur/batal): {cancellations:,}")
    print(f"Quantity <= 0                    : {qty_non_pos:,}")
    print(f"Price <= 0                       : {price_non_pos:,}")

    print("\n--- Rentang Tanggal & Pelanggan ---")
    print(f"Tanggal awal : {df['InvoiceDate'].min()}")
    print(f"Tanggal akhir: {df['InvoiceDate'].max()}")
    print(f"Unique Customer ID: {df['Customer ID'].nunique():,}")
    print("\nTop 5 Negara (berdasarkan jumlah baris):")
    print(df["Country"].value_counts().head(5))


if __name__ == "__main__":
    profile_dataset()

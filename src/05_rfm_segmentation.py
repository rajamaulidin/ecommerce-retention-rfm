from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
CLEAN_PARQUET = PROCESSED_DIR / "clean_transactions.parquet"
RFM_CSV = PROCESSED_DIR / "rfm_customers.csv"


def assign_segment(row: pd.Series) -> str:
    r, f, m = row["r_score"], row["f_score"], row["m_score"]
    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"
    if r >= 3 and f >= 4:
        return "Loyal Customers"
    if r >= 4 and f >= 2:
        return "Potential Loyalist"
    if r >= 4 and f == 1:
        return "New Customers"
    if r <= 2 and f >= 3:
        return "At Risk"
    if r <= 2 and f <= 2:
        return "Hibernating / Lost"
    return "Need Attention"


def build_rfm() -> None:
    df = pd.read_parquet(CLEAN_PARQUET)
    snapshot_date = df["invoice_date"].max() + pd.Timedelta(days=1)

    rfm = (
        df.groupby("customer_id")
        .agg(
            recency=("invoice_date", lambda x: (snapshot_date - x.max()).days),
            frequency=("invoice_no", "nunique"),
            monetary=("total_price", "sum"),
            country=("country", "first"),
        )
        .reset_index()
    )
    rfm["monetary"] = rfm["monetary"].round(2)

    # Skor 1-5: Recency makin kecil makin bagus (5), Frequency & Monetary makin besar makin bagus (5)
    rfm["r_score"] = pd.qcut(rfm["recency"], q=5, labels=[5, 4, 3, 2, 1]).astype(int)
    rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["m_score"] = pd.qcut(rfm["monetary"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5]).astype(int)

    rfm["rfm_score"] = rfm["r_score"].astype(str) + rfm["f_score"].astype(str) + rfm["m_score"].astype(str)
    rfm["segment"] = rfm.apply(assign_segment, axis=1)

    rfm.to_csv(RFM_CSV, index=False)

    summary = (
        rfm.groupby("segment")
        .agg(
            customers=("customer_id", "count"),
            avg_recency=("recency", "mean"),
            avg_frequency=("frequency", "mean"),
            total_revenue=("monetary", "sum"),
        )
        .sort_values("total_revenue", ascending=False)
    )
    summary["revenue_share_pct"] = (summary["total_revenue"] * 100 / summary["total_revenue"].sum()).round(2)
    summary["avg_recency"] = summary["avg_recency"].round(1)
    summary["avg_frequency"] = summary["avg_frequency"].round(1)
    summary["total_revenue"] = summary["total_revenue"].round(2)

    print(f"Snapshot Date: {snapshot_date.date()} | Total Pelanggan: {len(rfm):,}")
    print("\n=== Ringkasan Segmen RFM ===")
    print(summary.to_string())
    print(f"\nTersimpan ke: {RFM_CSV}")


if __name__ == "__main__":
    build_rfm()

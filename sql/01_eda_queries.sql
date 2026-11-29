-- Query 1: Tren Revenue, Jumlah Order, dan Pelanggan Aktif per Bulan
-- Tujuan: Melihat pola musiman (seasonality) dan pertumbuhan bisnis tiap bulan
SELECT
    invoice_month,
    COUNT(DISTINCT invoice_no) AS total_orders,
    COUNT(DISTINCT customer_id) AS active_customers,
    ROUND(SUM(total_price), 2) AS total_revenue
FROM transactions
GROUP BY invoice_month
ORDER BY invoice_month;

-- Query 2: Top 10 Negara berdasarkan Revenue & AOV (Average Order Value)
-- Tujuan: Membandingkan pasar utama (UK) vs pasar internasional
SELECT
    country,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT invoice_no) AS total_orders,
    ROUND(SUM(total_price), 2) AS total_revenue,
    ROUND(SUM(total_price) * 1.0 / COUNT(DISTINCT invoice_no), 2) AS avg_order_value
FROM transactions
GROUP BY country
ORDER BY total_revenue DESC
LIMIT 10;

-- Query 3: Top 10 Produk Penyumbang Revenue Terbesar
-- Tujuan: Mengetahui produk unggulan di katalog toko
SELECT
    stock_code,
    MAX(description) AS product_name,
    SUM(quantity) AS total_qty_sold,
    ROUND(SUM(total_price), 2) AS total_revenue
FROM transactions
GROUP BY stock_code
ORDER BY total_revenue DESC
LIMIT 10;

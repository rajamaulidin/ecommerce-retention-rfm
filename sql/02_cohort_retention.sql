-- Cohort Retention Analysis (Bulanan) menggunakan CTE
-- Catatan: cohort_index = 0 berarti bulan pertama pelanggan berbelanja

WITH customer_cohort AS (
    -- Langkah 1: Tentukan bulan pertama kali setiap pelanggan berbelanja (cohort_month)
    SELECT
        customer_id,
        MIN(invoice_month) AS cohort_month
    FROM transactions
    GROUP BY customer_id
),
customer_activities AS (
    -- Langkah 2: Gabungkan aktivitas tiap bulan pelanggan dengan cohort_month-nya,
    -- lalu hitung jarak bulannya (cohort_index)
    SELECT DISTINCT
        t.customer_id,
        c.cohort_month,
        t.invoice_month,
        (CAST(SUBSTR(t.invoice_month, 1, 4) AS INTEGER) - CAST(SUBSTR(c.cohort_month, 1, 4) AS INTEGER)) * 12
        + (CAST(SUBSTR(t.invoice_month, 6, 2) AS INTEGER) - CAST(SUBSTR(c.cohort_month, 6, 2) AS INTEGER)) AS cohort_index
    FROM transactions t
    JOIN customer_cohort c
        ON t.customer_id = c.customer_id
),
cohort_counts AS (
    -- Langkah 3: Hitung jumlah pelanggan aktif per cohort_month dan cohort_index
    SELECT
        cohort_month,
        cohort_index,
        COUNT(DISTINCT customer_id) AS active_customers
    FROM customer_activities
    GROUP BY cohort_month, cohort_index
),
cohort_sizes AS (
    -- Langkah 4: Ambil ukuran awal tiap cohort (saat cohort_index = 0)
    SELECT
        cohort_month,
        active_customers AS cohort_size
    FROM cohort_counts
    WHERE cohort_index = 0
)
-- Langkah 5: Hitung persentase retention_rate (%)
SELECT
    cc.cohort_month,
    cc.cohort_index,
    cs.cohort_size,
    cc.active_customers,
    ROUND(cc.active_customers * 100.0 / cs.cohort_size, 2) AS retention_rate
FROM cohort_counts cc
JOIN cohort_sizes cs
    ON cc.cohort_month = cs.cohort_month
ORDER BY cc.cohort_month, cc.cohort_index;

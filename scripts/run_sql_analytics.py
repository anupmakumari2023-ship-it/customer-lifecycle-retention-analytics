"""
SQLite Analytical Query Runner for Customer Lifecycle & Retention Analytics.
Loads raw CSV datasets into an in-memory SQLite database and executes
SQL CTE + NTILE(5) window-function queries to verify SQL analytics directly.
"""

import csv
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def create_analytics_connection(data_dir=DATA_DIR):
    """Load raw_customers.csv and raw_orders.csv into an in-memory SQLite database."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row

    conn.execute("""
        CREATE TABLE raw_customers (
            customer_id TEXT PRIMARY KEY,
            signup_date TEXT,
            acquisition_channel TEXT,
            region TEXT,
            device TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE raw_orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT,
            order_date TEXT,
            product_category TEXT,
            order_amount REAL,
            discount_percent REAL,
            payment_method TEXT,
            order_status TEXT
        )
    """)

    with open(os.path.join(data_dir, "raw_customers.csv"), "r", encoding="utf-8") as f:
        customers = list(csv.DictReader(f))
    conn.executemany(
        "INSERT INTO raw_customers VALUES (:customer_id, :signup_date, :acquisition_channel, :region, :device)",
        customers,
    )

    with open(os.path.join(data_dir, "raw_orders.csv"), "r", encoding="utf-8") as f:
        orders = list(csv.DictReader(f))
    conn.executemany(
        "INSERT INTO raw_orders VALUES (:order_id, :customer_id, :order_date, :product_category, :order_amount, :discount_percent, :payment_method, :order_status)",
        orders,
    )
    conn.commit()
    return conn


SQL_CHANNEL_ECONOMICS = """
WITH customer_orders AS (
    SELECT
        c.customer_id,
        c.acquisition_channel,
        COUNT(o.order_id) AS order_count,
        SUM(o.order_amount) AS lifetime_spend,
        CAST(julianday('2025-06-30') - julianday(MAX(o.order_date)) AS INTEGER) AS recency_days
    FROM raw_customers c
    INNER JOIN raw_orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'Completed'
    GROUP BY c.customer_id, c.acquisition_channel
)
SELECT
    acquisition_channel,
    COUNT(*) AS customers,
    ROUND(AVG(CASE WHEN recency_days > 90 THEN 100.0 ELSE 0.0 END), 1) AS churn_rate_pct,
    ROUND(AVG(lifetime_spend), 2) AS avg_ltv,
    ROUND(SUM(lifetime_spend), 2) AS total_revenue
FROM customer_orders
GROUP BY acquisition_channel
ORDER BY avg_ltv DESC;
"""

SQL_RFM_SEGMENTS = """
WITH rfm_base AS (
    SELECT
        customer_id,
        CAST(julianday('2025-06-30') - julianday(MAX(order_date)) AS INTEGER) AS recency_days,
        COUNT(order_id) AS frequency,
        ROUND(SUM(order_amount), 2) AS monetary_value,
        ROUND(AVG(discount_percent), 1) AS avg_discount_pct
    FROM raw_orders
    WHERE order_status = 'Completed'
    GROUP BY customer_id
),
rfm_scores AS (
    SELECT
        customer_id,
        recency_days,
        frequency,
        monetary_value,
        avg_discount_pct,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary_value ASC) AS m_score
    FROM rfm_base
)
SELECT
    CASE
        WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
        WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal Customers'
        WHEN r_score >= 4 AND f_score <= 2 THEN 'Promising Newcomers'
        WHEN r_score <= 2 AND f_score >= 3 THEN 'At-Risk High Spenders'
        WHEN avg_discount_pct >= 20.0 AND f_score <= 2 THEN 'Bargain Hunters'
        ELSE 'Hibernating / Churned'
    END AS customer_segment,
    COUNT(customer_id) AS total_customers,
    ROUND(SUM(monetary_value), 2) AS total_revenue,
    ROUND(AVG(monetary_value), 2) AS avg_clv,
    ROUND(AVG(recency_days), 1) AS avg_recency_days
FROM rfm_scores
GROUP BY customer_segment
ORDER BY total_revenue DESC;
"""


def run_sql_summary(data_dir=DATA_DIR):
    """Execute SQL analytics queries and return channel & RFM segment rows."""
    conn = create_analytics_connection(data_dir)
    try:
        channels = [dict(r) for r in conn.execute(SQL_CHANNEL_ECONOMICS).fetchall()]
        segments = [dict(r) for r in conn.execute(SQL_RFM_SEGMENTS).fetchall()]
        return channels, segments
    finally:
        conn.close()


if __name__ == "__main__":
    channels, segments = run_sql_summary()
    print("=== SQL: Acquisition Channel Performance ===")
    for ch in channels:
        print(f"{ch['acquisition_channel']:16} | {ch['customers']:4d} users | Churn {ch['churn_rate_pct']:5.1f}% | Avg LTV ${ch['avg_ltv']:7.2f} | Rev ${ch['total_revenue']:10,.2f}")
    print("\n=== SQL (NTILE Window Functions): RFM Behavioral Segments ===")
    for seg in segments:
        print(f"{seg['customer_segment']:24} | {seg['total_customers']:4d} users | Avg CLV ${seg['avg_clv']:7.2f} | Rev ${seg['total_revenue']:10,.2f} | Avg Recency {seg['avg_recency_days']}d")

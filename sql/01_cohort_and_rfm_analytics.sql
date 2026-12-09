-- =====================================================================
-- Enterprise Customer Lifecycle, Cohort Retention & RFM Segmentation
-- Compatible with PostgreSQL, Snowflake, BigQuery, and SQLite
-- Author: Anupma Kumari (@anupmakumari2023-ship-it)
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1. CLEANED ORDER BASE TABLE
-- Filters only completed transactions and handles date conversions
-- ---------------------------------------------------------------------
WITH cleaned_orders AS (
    SELECT 
        order_id,
        customer_id,
        CAST(order_date AS DATE) AS order_date,
        product_category,
        order_amount,
        discount_percent,
        payment_method
    FROM raw_orders
    WHERE order_status = 'Completed'
),

-- ---------------------------------------------------------------------
-- 2. CUSTOMER FIRST ORDER (COHORT MONTH)
-- Identifies the acquisition month for each customer
-- ---------------------------------------------------------------------
customer_cohorts AS (
    SELECT 
        c.customer_id,
        c.acquisition_channel,
        c.region,
        c.device,
        MIN(o.order_date) AS first_order_date,
        DATE_TRUNC('month', MIN(o.order_date)) AS cohort_month
    FROM raw_customers c
    INNER JOIN cleaned_orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.acquisition_channel, c.region, c.device
),

-- ---------------------------------------------------------------------
-- 3. MONTHLY ACTIVITY MATRIX (COHORT ANALYSIS)
-- Calculates month index offset between acquisition and subsequent orders
-- ---------------------------------------------------------------------
cohort_activity AS (
    SELECT 
        cc.cohort_month,
        cc.customer_id,
        (EXTRACT(YEAR FROM o.order_date) - EXTRACT(YEAR FROM cc.cohort_month)) * 12 +
        (EXTRACT(MONTH FROM o.order_date) - EXTRACT(MONTH FROM cc.cohort_month)) AS month_number
    FROM customer_cohorts cc
    INNER JOIN cleaned_orders o ON cc.customer_id = o.customer_id
),

cohort_sizes AS (
    SELECT 
        cohort_month,
        COUNT(DISTINCT customer_id) AS total_cohort_customers
    FROM customer_cohorts
    GROUP BY cohort_month
),

cohort_retention_summary AS (
    SELECT 
        ca.cohort_month,
        cs.total_cohort_customers,
        ca.month_number,
        COUNT(DISTINCT ca.customer_id) AS active_customers,
        ROUND((COUNT(DISTINCT ca.customer_id)::NUMERIC / cs.total_cohort_customers::NUMERIC) * 100.0, 2) AS retention_rate_pct
    FROM cohort_activity ca
    INNER JOIN cohort_sizes cs ON ca.cohort_month = cs.cohort_month
    GROUP BY ca.cohort_month, cs.total_cohort_customers, ca.month_number
    ORDER BY ca.cohort_month, ca.month_number
),

-- ---------------------------------------------------------------------
-- 4. RFM (RECENCY, FREQUENCY, MONETARY) METRICS
-- Benchmark Reference Date: 2025-06-30
-- ---------------------------------------------------------------------
rfm_base AS (
    SELECT 
        customer_id,
        DATE '2025-06-30' - MAX(order_date) AS recency_days,
        COUNT(order_id) AS frequency,
        ROUND(SUM(order_amount)::NUMERIC, 2) AS monetary_value,
        ROUND(AVG(discount_percent)::NUMERIC, 1) AS avg_discount_pct
    FROM cleaned_orders
    GROUP BY customer_id
),

-- ---------------------------------------------------------------------
-- 5. RFM QUINTILE SCORING (NTILE WINDOW FUNCTION)
-- ---------------------------------------------------------------------
rfm_scores AS (
    SELECT 
        customer_id,
        recency_days,
        frequency,
        monetary_value,
        avg_discount_pct,
        -- Higher recency days means longer absence -> lower score (1 is worst, 5 is best)
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary_value ASC) AS m_score
    FROM rfm_base
)

-- ---------------------------------------------------------------------
-- 6. FINAL SEGMENTATION ASSIGNMENT & REVENUE AGGREGATION
-- ---------------------------------------------------------------------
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
    ROUND(AVG(recency_days), 1) AS avg_days_since_purchase
FROM rfm_scores
GROUP BY 1
ORDER BY total_revenue DESC;

"""
Unit & Integration Tests for Customer Lifecycle & Retention Analytics.
Validates feature engineering, RFM quantile scoring, cohort retention matrix,
churn financial metrics, and SQLite SQL query consistency.
"""

import json
import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from src.data_pipeline import build_customer_metrics, load_csv
from src.rfm_analysis import compute_quantiles, run_rfm_segmentation, score_value
from src.cohort_analysis import compute_cohort_matrix, month_difference
from src.churn_insights import analyze_churn_drivers
from scripts.run_sql_analytics import run_sql_summary


class AnalyticsPipelineTestCase(unittest.TestCase):
    def test_empty_inputs_handled_safely(self):
        self.assertEqual(build_customer_metrics([], []), [])
        self.assertEqual(run_rfm_segmentation([]), [])
        empty_churn = analyze_churn_drivers([])
        self.assertEqual(empty_churn["total_customers"], 0)
        self.assertEqual(empty_churn["revenue_at_risk"], 0.0)

    def test_build_customer_metrics_filters_cancelled_and_invalid(self):
        customers = [
            {
                "customer_id": "C1",
                "signup_date": "2025-01-10",
                "acquisition_channel": "Referral",
                "region": "West",
                "device": "Desktop",
            }
        ]
        orders = [
            {
                "order_id": "O1",
                "customer_id": "C1",
                "order_date": "2025-05-01",
                "order_status": "Completed",
                "order_amount": "150.0",
                "discount_percent": "10",
            },
            {
                "order_id": "O2",
                "customer_id": "C1",
                "order_date": "2025-06-01",
                "order_status": "Cancelled",
                "order_amount": "500.0",
                "discount_percent": "0",
            },
            {
                "order_id": "O3",
                "customer_id": "C1",
                "order_date": "bad-date",
                "order_status": "Completed",
                "order_amount": "99.0",
                "discount_percent": "0",
            },
        ]
        profiles = build_customer_metrics(customers, orders)
        self.assertEqual(len(profiles), 1)
        self.assertEqual(profiles[0]["frequency"], 1)
        self.assertEqual(profiles[0]["monetary"], 150.0)
        self.assertEqual(profiles[0]["recency_days"], 60)
        self.assertEqual(profiles[0]["is_churned"], 0)

    def test_rfm_scoring_bounds(self):
        cutoffs = compute_quantiles([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
        self.assertEqual(len(cutoffs), 4)
        self.assertEqual(score_value(100, cutoffs, ascending=True), 5)
        self.assertEqual(score_value(5, cutoffs, ascending=True), 1)
        self.assertEqual(score_value(5, cutoffs, ascending=False), 5)

    def test_month_difference(self):
        import datetime
        self.assertEqual(month_difference(datetime.date(2024, 1, 15), datetime.date(2024, 3, 2)), 2)
        self.assertEqual(month_difference(datetime.date(2024, 11, 1), datetime.date(2025, 1, 20)), 2)

    def test_dataset_reconciliation_and_sql_queries(self):
        data_dir = os.path.join(BASE_DIR, "data")
        customers = load_csv(os.path.join(data_dir, "raw_customers.csv"))
        orders = load_csv(os.path.join(data_dir, "raw_orders.csv"))
        profiles = build_customer_metrics(customers, orders)
        segmented = run_rfm_segmentation(profiles)
        churn = analyze_churn_drivers(segmented)
        cohort = compute_cohort_matrix(customers, orders)

        with open(os.path.join(data_dir, "executive_metrics_summary.json"), "r", encoding="utf-8") as f:
            saved_summary = json.load(f)

        self.assertEqual(churn["total_customers"], saved_summary["total_customers"])
        self.assertEqual(churn["total_revenue"], saved_summary["total_revenue"])
        self.assertEqual(churn["revenue_at_risk"], saved_summary["revenue_at_risk"])
        self.assertEqual(len(cohort), 14)

        sql_channels, sql_segments = run_sql_summary(data_dir)
        self.assertEqual(len(sql_channels), 4)
        self.assertGreaterEqual(len(sql_segments), 5)
        sql_total_customers = sum(c["customers"] for c in sql_channels)
        self.assertEqual(sql_total_customers, saved_summary["total_customers"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

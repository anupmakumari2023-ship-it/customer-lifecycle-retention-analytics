"""
Data Cleaning, Ingestion, and Customer Feature Engineering Pipeline.
"""

import csv
import datetime
import os
from collections import defaultdict

BENCHMARK_DATE = datetime.date(2025, 6, 30)
CHURN_THRESHOLD_DAYS = 90

REQUIRED_CUSTOMER_COLS = {"customer_id", "signup_date", "acquisition_channel", "region", "device"}
REQUIRED_ORDER_COLS = {"order_id", "customer_id", "order_date", "order_status", "order_amount", "discount_percent"}


def load_csv(filepath, required_columns=None):
    """Load rows from a CSV file with existence and schema validation."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Required dataset not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"CSV file is empty or missing header: {filepath}")
        if required_columns:
            missing = set(required_columns) - set(reader.fieldnames)
            if missing:
                raise ValueError(f"Missing columns {sorted(missing)} in {filepath}")
        return list(reader)


def build_customer_metrics(customers, orders, benchmark_date=BENCHMARK_DATE, churn_threshold_days=CHURN_THRESHOLD_DAYS):
    """
    Consolidate raw customer and completed transaction tables into enriched analytical profiles.
    Skips records with missing dates or invalid numeric amounts cleanly.
    """
    if not customers or not orders:
        return []

    customer_orders = defaultdict(list)
    for ord_row in orders:
        if ord_row.get("order_status") != "Completed":
            continue
        c_id = ord_row.get("customer_id")
        if not c_id:
            continue
        try:
            order_dt = datetime.date.fromisoformat(ord_row["order_date"])
            amount = float(ord_row["order_amount"])
            discount = float(ord_row.get("discount_percent", 0.0))
        except (KeyError, TypeError, ValueError):
            continue
        if amount < 0:
            continue
        customer_orders[c_id].append((order_dt, amount, discount))

    enriched_profiles = []
    for cust in customers:
        c_id = cust.get("customer_id")
        c_orders = customer_orders.get(c_id, [])
        if not c_orders:
            continue

        dates = [item[0] for item in c_orders]
        amounts = [item[1] for item in c_orders]
        discounts = [item[2] for item in c_orders]

        first_date = min(dates)
        last_date = max(dates)
        recency_days = (benchmark_date - last_date).days
        lifespan_days = (last_date - first_date).days
        total_spend = sum(amounts)
        order_count = len(c_orders)
        avg_order_value = total_spend / order_count
        avg_discount = sum(discounts) / len(discounts)
        is_churned = 1 if recency_days > churn_threshold_days else 0

        signup_date = cust.get("signup_date", first_date.isoformat())
        enriched_profiles.append({
            "customer_id": c_id,
            "signup_date": signup_date,
            "cohort_month": signup_date[:7],
            "acquisition_channel": cust.get("acquisition_channel", "Unknown"),
            "region": cust.get("region", "Unknown"),
            "device": cust.get("device", "Unknown"),
            "first_order_date": first_date.isoformat(),
            "last_order_date": last_date.isoformat(),
            "recency_days": recency_days,
            "frequency": order_count,
            "monetary": round(total_spend, 2),
            "avg_order_value": round(avg_order_value, 2),
            "avg_discount_percent": round(avg_discount, 1),
            "lifespan_days": lifespan_days,
            "is_churned": is_churned,
        })

    return enriched_profiles

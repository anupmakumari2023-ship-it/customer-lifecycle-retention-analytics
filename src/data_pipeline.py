"""
Data Cleaning, Ingestion, and Customer Feature Engineering Pipeline
"""

import csv
import datetime
import os
from collections import defaultdict

BENCHMARK_DATE = datetime.date(2025, 6, 30)
CHURN_THRESHOLD_DAYS = 90

def load_csv(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def build_customer_metrics(customers, orders):
    """
    Consolidates raw customer and transaction tables into enriched analytical profiles.
    """
    customer_orders = defaultdict(list)
    for ord_row in orders:
        if ord_row["order_status"] == "Completed":
            customer_orders[ord_row["customer_id"]].append(ord_row)

    enriched_profiles = []
    
    for cust in customers:
        c_id = cust["customer_id"]
        c_orders = customer_orders.get(c_id, [])
        
        if not c_orders:
            continue
            
        dates = [datetime.date.fromisoformat(o["order_date"]) for o in c_orders]
        amounts = [float(o["order_amount"]) for o in c_orders]
        discounts = [float(o["discount_percent"]) for o in c_orders]
        
        first_date = min(dates)
        last_date = max(dates)
        recency_days = (BENCHMARK_DATE - last_date).days
        lifespan_days = (last_date - first_date).days
        total_spend = sum(amounts)
        order_count = len(c_orders)
        avg_order_value = total_spend / order_count
        avg_discount = sum(discounts) / len(discounts)
        is_churned = 1 if recency_days > CHURN_THRESHOLD_DAYS else 0
        
        enriched_profiles.append({
            "customer_id": c_id,
            "signup_date": cust["signup_date"],
            "cohort_month": cust["signup_date"][:7],  # YYYY-MM
            "acquisition_channel": cust["acquisition_channel"],
            "region": cust["region"],
            "device": cust["device"],
            "first_order_date": first_date.isoformat(),
            "last_order_date": last_date.isoformat(),
            "recency_days": recency_days,
            "frequency": order_count,
            "monetary": round(total_spend, 2),
            "avg_order_value": round(avg_order_value, 2),
            "avg_discount_percent": round(avg_discount, 1),
            "lifespan_days": lifespan_days,
            "is_churned": is_churned
        })
        
    return enriched_profiles

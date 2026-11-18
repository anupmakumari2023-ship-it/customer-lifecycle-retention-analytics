"""
Cohort Retention Matrix & Lifecycle Decay Engine
Calculates monthly cohort retention rates and tracks customer attrition curves over time.
"""

import datetime
from collections import defaultdict

def month_difference(date_a, date_b):
    """
    Returns the integer month index elapsed between date_a (cohort start) and date_b (order date).
    """
    return (date_b.year - date_a.year) * 12 + (date_b.month - date_a.month)

def compute_cohort_matrix(customers, orders):
    """
    Calculates the cohort retention table.
    Output: Dictionary mapping cohort_month -> list of active percentages per month index.
    """
    # Customer to signup/first cohort month
    customer_cohort = {}
    for c in customers:
        customer_cohort[c["customer_id"]] = datetime.date.fromisoformat(c["signup_date"])
        
    cohort_sizes = defaultdict(set)
    for c_id, s_date in customer_cohort.items():
        cohort_month_str = s_date.strftime("%Y-%m")
        cohort_sizes[cohort_month_str].add(c_id)
        
    # Month index activity tracking
    cohort_monthly_activity = defaultdict(lambda: defaultdict(set))
    
    for ord_row in orders:
        if ord_row["order_status"] != "Completed":
            continue
        c_id = ord_row["customer_id"]
        if c_id not in customer_cohort:
            continue
            
        signup_date = customer_cohort[c_id]
        order_date = datetime.date.fromisoformat(ord_row["order_date"])
        month_idx = month_difference(signup_date, order_date)
        
        cohort_month_str = signup_date.strftime("%Y-%m")
        if month_idx >= 0:
            cohort_monthly_activity[cohort_month_str][month_idx].add(c_id)
            
    # Compile table
    cohort_table = []
    all_cohorts = sorted(cohort_sizes.keys())
    max_months = 12
    
    for c_month in all_cohorts:
        size = len(cohort_sizes[c_month])
        retention_row = {
            "cohort_month": c_month,
            "cohort_size": size
        }
        for m_idx in range(max_months + 1):
            active_count = len(cohort_monthly_activity[c_month].get(m_idx, set()))
            rate = round((active_count / size) * 100, 1) if size > 0 else 0.0
            retention_row[f"month_{m_idx}"] = rate
            
        cohort_table.append(retention_row)
        
    return cohort_table

"""
Full Pipeline Execution Script
Runs data ingestion, feature engineering, RFM segmentation, cohort matrix generation,
and churn impact analysis, exporting clean datasets for dashboard and reporting.
"""

import csv
import json
import os
import sys

# Ensure src is in sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from src.data_pipeline import load_csv, build_customer_metrics
from src.rfm_analysis import run_rfm_segmentation
from src.cohort_analysis import compute_cohort_matrix
from src.churn_insights import analyze_churn_drivers

DATA_DIR = os.path.join(BASE_DIR, "data")

def main():
    print("=" * 65)
    print("🚀 Running Enterprise Customer Retention & Lifecycle Analytics Pipeline")
    print("=" * 65)
    
    # 1. Ingest Raw Datasets
    cust_file = os.path.join(DATA_DIR, "raw_customers.csv")
    ord_file = os.path.join(DATA_DIR, "raw_orders.csv")
    
    if not os.path.exists(cust_file) or not os.path.exists(ord_file):
        print("[-] Raw datasets missing. Generating first...")
        from scripts.generate_dataset import main as gen_main
        gen_main()
        
    customers = load_csv(cust_file)
    orders = load_csv(ord_file)
    print(f"[+] Loaded {len(customers):,} customers and {len(orders):,} orders.")
    
    # 2. Build Customer Metrics
    print("[+] Consolidating transactional lifecycle metrics...")
    profiles = build_customer_metrics(customers, orders)
    
    # 3. RFM Segmentation
    print("[+] Calculating RFM quintile distribution and behavioral personas...")
    rfm_results = run_rfm_segmentation(profiles)
    
    # Export RFM Dataset
    rfm_path = os.path.join(DATA_DIR, "customer_rfm_segments.csv")
    rfm_fields = list(rfm_results[0].keys())
    with open(rfm_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rfm_fields)
        writer.writeheader()
        writer.writerows(rfm_results)
    print(f"[✓] Exported {len(rfm_results):,} segmented profiles -> {rfm_path}")
    
    # 4. Cohort Retention Matrix
    print("[+] Computing monthly cohort retention curves...")
    cohort_matrix = compute_cohort_matrix(customers, orders)
    
    cohort_path = os.path.join(DATA_DIR, "cohort_retention_matrix.csv")
    cohort_fields = list(cohort_matrix[0].keys())
    with open(cohort_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=cohort_fields)
        writer.writeheader()
        writer.writerows(cohort_matrix)
    print(f"[✓] Exported cohort retention matrix -> {cohort_path}")
    
    # 5. Churn Insights & Financial Analytics
    print("[+] Calculating channel attrition and revenue-at-risk...")
    churn_metrics = analyze_churn_drivers(rfm_results)
    
    summary_path = os.path.join(DATA_DIR, "executive_metrics_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(churn_metrics, f, indent=2)
    print(f"[✓] Exported executive KPI summary -> {summary_path}")
    
    # Print Executive Highlights
    print("\n" + "=" * 65)
    print("📈 EXECUTIVE PERFORMANCE SUMMARY")
    print("=" * 65)
    print(f"Total Customer Accounts:     {churn_metrics['total_customers']:,}")
    print(f"Cumulative Gross Revenue:    ${churn_metrics['total_revenue']:,.2f}")
    print(f"Blended Churn Rate:          {churn_metrics['overall_churn_rate_pct']}%")
    print(f"Revenue at Risk (Churned):   ${churn_metrics['revenue_at_risk']:,.2f}")
    print("\n--- Breakdown by RFM Persona ---")
    for s in churn_metrics["segment_breakdown"]:
        print(f" • {s['segment']:24} | {s['customer_count']:4d} users ({s['pct_of_base']:4.1f}%) | ${s['total_revenue']:10,.2f}")
    print("=" * 65 + "\n")

if __name__ == "__main__":
    main()

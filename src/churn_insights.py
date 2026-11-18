"""
Churn Analytics & Financial Impact Diagnostic Engine
Evaluates revenue-at-risk, channel attrition rates, and strategic mitigation ROI.
"""

from collections import defaultdict

def analyze_churn_drivers(segmented_customers):
    """
    Computes churn rate by acquisition channel, region, device, and RFM segment.
    """
    channel_stats = defaultdict(lambda: {"total": 0, "churned": 0, "revenue": 0.0})
    segment_stats = defaultdict(lambda: {"total": 0, "churned": 0, "revenue": 0.0})
    
    total_revenue = 0.0
    total_churned_revenue = 0.0
    total_customers = len(segmented_customers)
    total_churned = 0
    
    for c in segmented_customers:
        rev = c["monetary"]
        is_churn = c["is_churned"]
        ch = c["acquisition_channel"]
        seg = c["rfm_segment"]
        
        total_revenue += rev
        if is_churn:
            total_churned += 1
            total_churned_revenue += rev
            
        channel_stats[ch]["total"] += 1
        channel_stats[ch]["revenue"] += rev
        if is_churn:
            channel_stats[ch]["churned"] += 1
            
        segment_stats[seg]["total"] += 1
        segment_stats[seg]["revenue"] += rev
        if is_churn:
            segment_stats[seg]["churned"] += 1
            
    # Compile channel breakdown
    channel_report = []
    for ch, stats in channel_stats.items():
        rate = round((stats["churned"] / stats["total"]) * 100, 1) if stats["total"] > 0 else 0
        avg_ltv = round(stats["revenue"] / stats["total"], 2) if stats["total"] > 0 else 0
        channel_report.append({
            "channel": ch,
            "customers": stats["total"],
            "churn_rate_pct": rate,
            "avg_ltv": avg_ltv,
            "total_revenue": round(stats["revenue"], 2)
        })
        
    segment_report = []
    for seg, stats in segment_stats.items():
        pct_of_base = round((stats["total"] / total_customers) * 100, 1)
        segment_report.append({
            "segment": seg,
            "customer_count": stats["total"],
            "pct_of_base": pct_of_base,
            "total_revenue": round(stats["revenue"], 2),
            "avg_customer_value": round(stats["revenue"] / stats["total"], 2)
        })
        
    return {
        "total_customers": total_customers,
        "total_revenue": round(total_revenue, 2),
        "overall_churn_rate_pct": round((total_churned / total_customers) * 100, 1),
        "revenue_at_risk": round(total_churned_revenue, 2),
        "channel_breakdown": channel_report,
        "segment_breakdown": segment_report
    }

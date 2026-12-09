"""
Churn Analytics & Financial Impact Diagnostic Engine.
Evaluates revenue-at-risk, channel attrition rates, and segment concentration.
"""

from collections import defaultdict


def analyze_churn_drivers(segmented_customers):
    """Compute churn rate and revenue metrics by acquisition channel and RFM segment."""
    if not segmented_customers:
        return {
            "total_customers": 0,
            "total_revenue": 0.0,
            "overall_churn_rate_pct": 0.0,
            "revenue_at_risk": 0.0,
            "channel_breakdown": [],
            "segment_breakdown": [],
        }

    channel_stats = defaultdict(lambda: {"total": 0, "churned": 0, "revenue": 0.0})
    segment_stats = defaultdict(lambda: {"total": 0, "churned": 0, "revenue": 0.0})

    total_revenue = 0.0
    total_churned_revenue = 0.0
    total_customers = len(segmented_customers)
    total_churned = 0

    for c in segmented_customers:
        rev = float(c["monetary"])
        is_churn = int(c["is_churned"])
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

    channel_report = []
    for ch, stats in channel_stats.items():
        count = stats["total"]
        rate = round((stats["churned"] / count) * 100, 1) if count > 0 else 0.0
        avg_ltv = round(stats["revenue"] / count, 2) if count > 0 else 0.0
        channel_report.append({
            "channel": ch,
            "customers": count,
            "churn_rate_pct": rate,
            "avg_ltv": avg_ltv,
            "total_revenue": round(stats["revenue"], 2),
        })

    segment_report = []
    for seg, stats in segment_stats.items():
        count = stats["total"]
        pct_of_base = round((count / total_customers) * 100, 1) if total_customers > 0 else 0.0
        avg_val = round(stats["revenue"] / count, 2) if count > 0 else 0.0
        segment_report.append({
            "segment": seg,
            "customer_count": count,
            "pct_of_base": pct_of_base,
            "total_revenue": round(stats["revenue"], 2),
            "avg_customer_value": avg_val,
        })

    return {
        "total_customers": total_customers,
        "total_revenue": round(total_revenue, 2),
        "overall_churn_rate_pct": round((total_churned / total_customers) * 100, 1),
        "revenue_at_risk": round(total_churned_revenue, 2),
        "channel_breakdown": channel_report,
        "segment_breakdown": segment_report,
    }

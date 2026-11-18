"""
RFM (Recency, Frequency, Monetary) Customer Segmentation Engine
Assigns quantile scores (1-5) and segments customers into actionable behavioral cohorts.
"""

def compute_quantiles(values, num_buckets=5):
    """
    Computes quantile cutoffs for 1 to 5 scoring.
    """
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    cutoffs = []
    for i in range(1, num_buckets):
        idx = int(n * (i / num_buckets))
        cutoffs.append(sorted_vals[idx])
    return cutoffs

def score_value(val, cutoffs, ascending=True):
    """
    Assigns score 1-5. If ascending=True, higher value = higher score (Frequency, Monetary).
    If ascending=False, lower value = higher score (Recency: fewer days ago is better).
    """
    score = 1
    for cutoff in cutoffs:
        if val > cutoff:
            score += 1
        else:
            break
    return score if ascending else (6 - score)

def segment_rfm(r_score, f_score, m_score, discount_avg):
    """
    Maps R-F-M scores to executive customer personas.
    """
    combined_score = f"{r_score}{f_score}{m_score}"
    avg_score = (r_score + f_score + m_score) / 3.0
    
    if r_score >= 4 and f_score >= 4 and m_score >= 4:
        return "Champions", "Highest value, frequent recent purchasers; prime candidates for VIP rewards and brand advocacy."
    elif r_score >= 3 and f_score >= 3:
        return "Loyal Customers", "Consistent regular buyers with healthy basket sizes; responsive to loyalty tier perks."
    elif r_score >= 4 and f_score <= 2:
        return "Promising Newcomers", "Recent purchasers with potential to become loyalists; target with cross-sell onboarding."
    elif r_score <= 2 and f_score >= 3:
        return "At-Risk High Spenders", "Previously active loyal customers who haven't ordered recently; urgently need re-engagement."
    elif discount_avg >= 20.0 and f_score <= 2:
        return "Bargain Hunters", "High discount sensitivity with low natural repeat rate; only purchase during promotional clearance."
    else:
        return "Hibernating / Churned", "Long inactivity, low order volume; lowest ROI for outbound ad spend."

def run_rfm_segmentation(customer_profiles):
    """
    Enriches customer profiles with RFM scores and designated personas.
    """
    r_vals = [p["recency_days"] for p in customer_profiles]
    f_vals = [p["frequency"] for p in customer_profiles]
    m_vals = [p["monetary"] for p in customer_profiles]
    
    r_cutoffs = compute_quantiles(r_vals)
    f_cutoffs = compute_quantiles(f_vals)
    m_cutoffs = compute_quantiles(m_vals)
    
    segmented = []
    for p in customer_profiles:
        r_s = score_value(p["recency_days"], r_cutoffs, ascending=False)
        f_s = score_value(p["frequency"], f_cutoffs, ascending=True)
        m_s = score_value(p["monetary"], m_cutoffs, ascending=True)
        
        segment, description = segment_rfm(r_s, f_s, m_s, p["avg_discount_percent"])
        
        row = dict(p)
        row["r_score"] = r_s
        row["f_score"] = f_s
        row["m_score"] = m_s
        row["rfm_cell"] = f"{r_s}{f_s}{m_s}"
        row["rfm_segment"] = segment
        row["segment_description"] = description
        segmented.append(row)
        
    return segmented

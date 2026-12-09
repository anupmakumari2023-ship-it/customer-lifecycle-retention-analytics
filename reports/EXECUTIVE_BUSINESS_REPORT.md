# 📊 Executive Business Intelligence Report: Customer Retention & Lifecycle Dynamics

**Author:** Anupma Kumari ([@anupmakumari2023-ship-it](https://github.com/anupmakumari2023-ship-it))  
**Analysis Period:** January 2024 – June 2025 (Benchmark Date: `2025-06-30`)  
**Dataset Scope:** 1,500 Registered Accounts (1,447 Active Purchasing Accounts) | 4,969 Completed Orders | \$425,691.11 Gross Revenue

---

## 🎯 Executive Summary

This diagnostic analysis evaluates e-commerce customer retention, purchase frequency decay, and unit economics across 14 monthly customer cohorts (`2024-01` through `2025-02`). By synthesizing transactional event logs into **Recency, Frequency, and Monetary (RFM)** behavioral segments and longitudinal cohort retention matrices, we quantify customer attrition drivers and prioritize high-ROI retention levers.

### Verified Headline Metrics (`data/executive_metrics_summary.json`):
* **Total Cumulative Revenue:** **\$425,691.11** across **1,447** purchasing customer accounts.
* **Average Customer Lifetime Value (CLV):** **\$294.19** per purchasing customer.
* **Overall 90-Day Churn Rate:** **77.0%** (customers with `recency_days > 90` as of `2025-06-30`).
* **Revenue at Risk (Churned Accounts):** **\$227,588.96** in historical spend belongs to currently inactive (>90 days) accounts.

---

## 🔍 Key Analytical Findings

### 1. Pareto Concentration in Customer Revenue
Customer value is heavily concentrated in the top behavioral tier:
* **Champions** represent **22.8% of the customer base** (330 accounts) yet generate **54.2% of total cumulative revenue** (**\$230,914.96**).
* The average lifetime spend of a Champion (**\$699.74**) is **2.38x** the overall customer average (\$294.19) and **7.2x** the Hibernating / Churned segment average (\$96.94).
* **Strategic Implication:** Protecting the 330 Champion accounts via a VIP loyalty tier yields disproportionate revenue stability compared to cold acquisition.

### 2. The Month-1 Retention Cliff (`data/cohort_retention_matrix.csv`)
Longitudinal cohort tracking across all 14 cohorts (`2024-01` to `2025-02`) reveals a steep early drop-off:
* **Month 0 Activity:** **90.3%** average first-month purchase rate across cohorts.
* **Month 1 Retention:** Drops to **30.4%** average active rate (a **59.9 percentage-point drop** from Month 0).
* **Month 2–3 Stabilization:** Stabilizes near **25.3%** in Month 2 and **22.6%** in Month 3.
* **Strategic Implication:** The highest leverage for retention interventions is inside the **first 21–30 days post-signup** to convert one-time buyers into repeat customers.

### 3. Acquisition Channel Unit Economics
| Channel | Customers | Share | 90-Day Churn Rate | Avg Customer LTV | Total Revenue |
|---|---:|---:|---:|---:|---:|
| **Referral** | 289 | 20.0% | **65.1%** | **\$423.04** | \$122,258.66 |
| **Organic Search** | 491 | 33.9% | 74.3% | \$323.25 | \$158,713.95 |
| **Email Campaign** | 242 | 16.7% | 72.3% | \$286.44 | \$69,319.57 |
| **Paid Social** | 425 | 29.4% | **90.8%** | **\$177.41** | \$75,398.93 |

* **Observation:** **Referral** produces the highest average LTV (**\$423.04**) and lowest churn (**65.1%**).
* **Paid Social** delivers 425 customers (29.4% of base) but suffers a **90.8%** churn rate and the lowest LTV (**\$177.41**), indicating heavy reliance on one-time promo buyers.

---

## ⚠️ Financial Risk Assessment: At-Risk High Spenders

RFM segmentation identified **201 high-value accounts (13.9% of base)** categorized as **At-Risk High Spenders**:
* These accounts previously ordered frequently ($F \ge 3$) and generated **\$54,946.59** in historical revenue (**\$273.37** average CLV).
* Their recency has fallen into the bottom two quintiles ($R \le 2$), signaling imminent permanent churn without targeted winback outreach.

---

## 🚀 Strategic Recommendations & Simulated Recovery

1. **Automated Day-21 Winback Sequence:** Trigger personalized replenishment/cross-sell reminders before the 30-day drop-off window.
2. **VIP Tier for 330 Champions:** Formalize early access and priority perks to safeguard **\$230,914.96** (54.2% of revenue).
3. **Reallocate Paid Social Spend Toward Referral:** Shift marginal Paid Social budget (90.8% churn, \$177.41 LTV) into Referral incentives (65.1% churn, \$423.04 LTV).
4. **Winback Campaign for 201 At-Risk High Spenders:** At a **20% winback rate** with a **10% discount incentive** (as modeled in `dashboard/app.py`), net recovered historical spend is **\$9,890.39** (`\$54,946.59 × 0.20 × 0.90`).

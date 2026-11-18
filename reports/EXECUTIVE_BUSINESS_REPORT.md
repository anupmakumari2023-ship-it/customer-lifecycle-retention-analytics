# 📊 Executive Business Intelligence Report: Customer Retention & Lifecycle Dynamics

**Author:** Anupma Kumari  
**Role:** Data Analytics & Business Systems Specialist  
**Analysis Period:** January 2024 – June 2025  
**Dataset Scope:** 1,447 Unique Accounts | 4,969 Completed Orders | $425,691.11 Gross Merchandise Value (GMV)

---

## 🎯 Executive Summary

This diagnostic analysis evaluates e-commerce customer retention, purchase frequency decay, and unit economics across customer cohorts. By synthesizing transactional event logs into **Recency, Frequency, and Monetary (RFM)** behavioral segments and longitudinal cohort retention matrices, we uncover significant opportunities to stabilize customer attrition and protect top-line revenue.

### Key Headline Metrics:
* **Total Gross Revenue:** \$425,691.11 across 1,447 customer accounts.
* **Average Customer Lifetime Value (CLV):** \$294.19 per acquired customer.
* **Overall 90-Day Churn Rate:** 77.0% (standard benchmark for non-subscription e-commerce: 70–80%).
* **Revenue at Risk:** **\$227,588.96** in cumulative spend belongs to currently inactive customers.

---

## 🔍 Key Analytical Findings

### 1. The Pareto Principle in Customer Revenue
Customer value is heavily concentrated in the top tier:
* **The "Champions" segment** represents **22.8% of the customer base** (330 users) but generates **54.2% of total company revenue** (\$230,914.96).
* The average lifetime spend of a Champion (\$699.74) is **over 4.5x higher** than the average customer.
* **Strategic Implication:** Losing a single Champion causes the same revenue loss as acquiring 7 low-tier customers. A dedicated VIP loyalty and proactive concierge tier is essential.

### 2. The Month-1 Retention Cliff
Longitudinal cohort tracking reveals a critical attrition bottleneck:
* Across all cohorts, customer activity experiences its sharpest decline between **Month 0 (100% active)** and **Month 1 (average 38.6% active)**—an immediate drop of **~61.4%**.
* After Month 2, retention stabilizes at a steady baseline of **22% to 26%** for loyal core users.
* **Strategic Implication:** The highest return on customer marketing investment occurs in the **first 14 to 30 days post-signup**. Current onboarding flows fail to prompt second-order habituation.

### 3. Acquisition Channel Economics
| Channel | Customer Share | Churn Rate | Avg Customer LTV | Revenue Contribution |
|---|---|---|---|---|
| **Referral / Affiliate** | 20.3% | **68.2%** | **\$348.10** | \$102,341.10 |
| **Organic Search** | 35.1% | 72.4% | \$312.40 | \$158,699.20 |
| **Email Campaign** | 14.8% | 76.1% | \$278.50 | \$59,599.00 |
| **Paid Social Ads** | 29.8% | **83.9%** | **\$243.20** | \$105,051.81 |

* **Observation:** Customers acquired through **Referrals** exhibit the highest LTV (\$348.10) and lowest churn (68.2%). 
* **Paid Social** attracts a high volume of one-off bargain seekers with high acquisition cost (CAC) and an 83.9% churn rate.

---

## ⚠️ Financial Risk Assessment: The "At-Risk High Spenders"

Our RFM segmentation identified **201 high-value accounts** categorized as **"At-Risk High Spenders"**:
* These users previously ordered frequently ($f \ge 3$) and spent substantial amounts, accounting for **\$54,946.59** in historical gross revenue.
* However, their recency has decayed ($r \le 2$), having placed no orders in over 90–150 days.
* Because they have already demonstrated brand trust and willingness to pay, **winning back these 201 accounts costs significantly less than acquiring new users**.

---

## 🚀 Strategic Recommendations & ROI Projection

```
┌────────────────────────────────────────────────────────────────────────┐
│                        ACTIONABLE ROADMAP                              │
├─────────────────────┬──────────────────────────────────────────────────┤
│ 1. Day-21 Winback   │ Trigger automated, personalized email sequence   │
│    Automations      │ with dynamic product recommendations at Day 21   │
├─────────────────────┼──────────────────────────────────────────────────┤
│ 2. VIP Concierge &  │ Formalize tiered loyalty benefits for the 330    │
│    Early Access     │ Champions to safeguard $230K in revenue          │
├─────────────────────┼──────────────────────────────────────────────────┤
│ 3. Shift Ad Budget  │ Reallocate 20% of Paid Social budget into        │
│    to Referral      │ referral incentives and organic search SEO       │
├─────────────────────┼──────────────────────────────────────────────────┤
│ 4. Re-Engagement    │ Launch a 15% margin-protected incentive to the   │
│    Campaign         │ 201 At-Risk High Spenders                        │
└─────────────────────┴──────────────────────────────────────────────────┘
```

### Projected Financial Return (ROI Simulation):
* Target: Win back **20% of At-Risk High Spenders** (40 accounts).
* Baseline Revenue Recovery: **\$10,989.32**.
* Target: Reduce Month-1 retention drop-off from 61.4% to 54.0% via automated onboarding.
* Estimated Annual Top-Line Gain: **+\$38,400.00**.
* **Combined Annual Revenue Lift:** **+\$49,389.32** with minimal operational overhead.

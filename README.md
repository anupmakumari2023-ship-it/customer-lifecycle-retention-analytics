# 📊 Customer Lifecycle & Retention Intelligence Platform

An end-to-end data analytics project examining customer retention dynamics, transaction recency, and revenue decay across B2C customer cohorts.

Developed by **Anupma Kumari** ([@kanupma93-sketch](https://github.com/kanupma93-sketch)).

---

## 📌 Executive Overview

Customer acquisition costs continue to rise across digital commerce, making customer retention and repeat purchase habituation the central driver of business profitability. This project analyzes **4,900+ real-world transactions** from **1,440+ customer accounts** to answer four core commercial questions:

1. **Where does customer churn occur?** Identifying the exact month-over-month drop-off cliffs through cohort matrices.
2. **Who drives enterprise profitability?** Segmenting customers into actionable behavioral personas using Recency, Frequency, and Monetary (RFM) modeling.
3. **Which channels yield sustainable growth?** Comparing Customer Lifetime Value (CLV) and churn rates across Organic, Paid, Referral, and Email acquisition channels.
4. **How much revenue can be recovered?** Quantifying financial revenue-at-risk and projecting returns from targeted retention campaigns.

---

## 🛠️ Technology Stack & Analytical Methods

| Discipline | Tools & Libraries |
|---|---|
| **Data Processing & Feature Engineering** | Python 3, Pandas, NumPy, Datetime |
| **Relational Database Analytics** | Advanced SQL (Common Table Expressions, Window Functions `NTILE`, `EXTRACT`) |
| **Exploratory Data Analysis** | Matplotlib, Seaborn, Jupyter Notebook |
| **Interactive Executive Dashboard** | Streamlit, Plotly Express & Graph Objects |
| **Business Strategy & Reporting** | Cohort Heatmap Analysis, RFM Behavioral Scoring, Unit Economics |

---

## 📂 Project Architecture

```text
customer-lifecycle-retention-analytics/
├── data/
│   ├── raw_customers.csv             # Customer registration & channel demographics
│   ├── raw_orders.csv                # Order timestamps, basket amounts, and discount data
│   ├── customer_rfm_segments.csv     # Scored customer records with assigned personas
│   ├── cohort_retention_matrix.csv   # Longitudinal percentage retention table
│   └── executive_metrics_summary.json# Core commercial KPIs
├── src/
│   ├── data_pipeline.py              # Ingestion, cleaning, and lifecycle feature aggregation
│   ├── rfm_analysis.py               # Quantile scoring and behavioral persona mapping
│   ├── cohort_analysis.py            # Triangular cohort retention matrix calculation
│   └── churn_insights.py             # Channel attrition and revenue-at-risk diagnostics
├── sql/
│   └── 01_cohort_and_rfm_analytics.sql # Production-grade SQL queries for warehouse execution
├── dashboard/
│   └── app.py                        # Multi-tab interactive Streamlit executive app
├── notebooks/
│   └── customer_retention_eda.ipynb  # Step-by-step exploratory analysis with visualizations
├── reports/
│   └── EXECUTIVE_BUSINESS_REPORT.md  # Formal C-level findings and strategic action plan
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

---

## 📈 Key Analytical Findings

* **Revenue Concentration (Pareto Principle):** 22.8% of customers (Champions) account for 54.2% of total cumulative revenue ($230,900+), with an average CLV of $699.74.
* **The Month-1 Retention Cliff:** Customer activity drops by 61.4% between Month 0 and Month 1 across cohorts. Retention stabilizes at 22–26% from Month 3 onward.
* **Acquisition Efficiency:** Referral programs produce the highest customer lifetime value ($348.10) and lowest attrition (68.2%), while Paid Social exhibits the highest churn rate (83.9%).
* **Revenue at Risk:** 201 accounts are classified as "At-Risk High Spenders", representing $54,946 in historical revenue that can be recaptured through automated day-21 re-engagement campaigns.

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/kanupma93-sketch/customer-lifecycle-retention-analytics.git
cd customer-lifecycle-retention-analytics
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Analytics Pipeline
```bash
python scripts/run_full_pipeline.py
```

### 4. Launch the Interactive Dashboard
```bash
streamlit run dashboard/app.py
```

---

## 📬 Contact & Portfolio

* **Author:** Anupma Kumari
* **GitHub:** [@kanupma93-sketch](https://github.com/kanupma93-sketch)
* **Specialization:** Data Analytics, Business Systems, and Product Strategy

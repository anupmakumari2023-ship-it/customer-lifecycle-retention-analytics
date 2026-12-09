# 📊 Customer Lifecycle & Retention Intelligence Platform

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-CTEs_%26_Window_Functions-003B57?logo=sqlite&logoColor=white)](sql/01_cohort_and_rfm_analytics.sql)
[![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit_%2B_Plotly-FF4B4B?logo=streamlit&logoColor=white)](dashboard/app.py)
[![Tests](https://img.shields.io/badge/Tests-5%2F5_Passing-success)](#-testing--verification)

An end-to-end **Data Analytics & Business Intelligence** platform analyzing B2C e-commerce customer retention, acquisition channel unit economics, **Recency-Frequency-Monetary (RFM)** segmentation, and **monthly cohort retention decay** across **1,500 registered customer accounts** (**1,447 purchasing accounts**, **4,969 completed orders**, **\$425,691.11 gross revenue**).

Developed by **Anupma Kumari** ([@anupmakumari2023-ship-it](https://github.com/anupmakumari2023-ship-it)).

---

## 📋 Table of Contents
- [Business Problem Statement](#-business-problem-statement)
- [Project Objectives](#-project-objectives)
- [Key Analytical Frameworks Explained](#-key-analytical-frameworks-explained)
- [Technology Stack](#-technology-stack)
- [End-to-End Analytics Workflow](#-end-to-end-analytics-workflow)
- [Verified Findings & Visualizations](#-verified-findings--visualizations)
- [Verified SQL Query Results](#-verified-sql-query-results)
- [Actionable Business Recommendations](#-actionable-business-recommendations)
- [Folder Structure](#-folder-structure)
- [Installation & Quick Start](#-installation--quick-start)
- [Testing & Verification](#-testing--verification)
- [Author & Contact](#-author--contact)

---

## 🎯 Business Problem Statement

As customer acquisition costs rise in digital commerce, relying on top-of-funnel ad spend without retention intelligence erodes profitability. Leadership needs quantitative answers to four operational questions:
1. **Where does retention break down?** Which post-signup months show the steepest customer drop-off?
2. **Who drives revenue?** Which behavioral customer segments generate sustainable revenue vs. discount-driven one-off orders?
3. **Which acquisition channels actually pay off?** How do **Referral, Organic Search, Email Campaign, and Paid Social** compare on Customer Lifetime Value (LTV) and 90-day churn?
4. **How much revenue is recoverable?** How many previously loyal buyers are drifting into inactivity, and what winback ROI can be expected?

---

## 🎯 Project Objectives

- **Reproducible Python ETL Pipeline:** Filter valid completed orders, handle malformed records, and engineer per-customer lifecycle features (`recency_days`, `frequency`, `monetary`, `avg_order_value`, `avg_discount_percent`, `lifespan_days`, `is_churned`).
- **Dual Python & SQL Analytics:** Implement RFM quintile scoring and cohort retention both in modular Python (`src/`) and in warehouse-ready SQL using **CTEs** and **`NTILE(5)` window functions** (`sql/01_cohort_and_rfm_analytics.sql`, runnable locally via `scripts/run_sql_analytics.py`).
- **Interactive Executive BI Dashboard:** Provide channel, region, and device filtering, cohort heatmaps, CLV distribution histograms, CSV export, and a retention winback simulator in `dashboard/app.py`.
- **Automated Verification:** Validate pipeline edge cases, JSON/CSV reconciliation, and SQLite window-function outputs with `unittest`.

---

## 📐 Key Analytical Frameworks Explained

| Framework | Implementation in This Repository | Business Value |
|---|---|---|
| **RFM Segmentation** | Scores each buyer `1–5` on **Recency** (days since last order as of `2025-06-30`, lower is better), **Frequency** (completed orders), and **Monetary** (total spend), mapping into 6 personas (`Champions`, `Loyal Customers`, `Promising Newcomers`, `At-Risk High Spenders`, `Bargain Hunters`, `Hibernating / Churned`). | Prioritizes VIP retention vs. winback vs. low-ROI ad suppression. |
| **Cohort Analysis** | Groups accounts by `signup_date` month (`2024-01` to `2025-02`) and computes active purchasing percentage across `M+0` through `M+12` (`src/cohort_analysis.py`). | Pinpoints exact early-lifecycle attrition cliffs independent of total user growth. |
| **Customer Lifetime Value (CLV)** | Aggregates cumulative net order spend per account (`monetary`) and compares average CLV across acquisition channels and personas. | Determines how much acquisition cost (CAC) each channel can sustainably support. |
| **90-Day Churn Analysis** | Flags accounts with `recency_days > 90` (`is_churned = 1`) and quantifies historical **Revenue at Risk** (`src/churn_insights.py`). | Measures financial exposure and sizes targeted winback campaigns. |

---

## 🛠️ Technology Stack

- **Data Processing & Validation:** Python 3, `csv`, `datetime`, Pandas, NumPy
- **Relational SQL Analytics:** SQLite 3 (`sqlite3`), PostgreSQL/Snowflake-compatible CTEs & Window Functions (`NTILE`, `EXTRACT`, `DATE_TRUNC`)
- **Visualization & BI:** Streamlit, Plotly Express, Matplotlib, Seaborn, Jupyter Notebook
- **Testing:** Python `unittest` (`tests/test_analytics_pipeline.py`)

---

## 🔄 End-to-End Analytics Workflow

```mermaid
flowchart LR
    A["Raw CSVs<br/>(1,500 Customers, 4,969 Orders)"] --> B["Data Cleaning & Feature Engineering<br/>(src/data_pipeline.py)"]
    B --> C["RFM Quintile Segmentation<br/>(src/rfm_analysis.py)"]
    B --> D["14-Cohort Retention Matrix<br/>(src/cohort_analysis.py)"]
    C --> E["Channel & Revenue-at-Risk Engine<br/>(src/churn_insights.py)"]
    A --> F["SQLite / Warehouse SQL<br/>(CTEs + NTILE Window Functions)"]
    C --> G["Interactive Streamlit Dashboard<br/>(dashboard/app.py)"]
    D --> G
    E --> H["Executive Report & KPI JSON<br/>(reports/ & data/)"]
```

---

## 📈 Verified Findings & Visualizations

![Verified Customer Retention & Channel Economics Overview](assets/retention_dashboard_overview.png)
*Visual summary generated directly from `data/executive_metrics_summary.json` and `data/cohort_retention_matrix.csv` (Benchmark Date: `2025-06-30`).*

### 1. Executive Headline KPIs (`data/executive_metrics_summary.json`)
- **Total Purchasing Accounts:** **1,447** (out of 1,500 registered accounts)
- **Cumulative Gross Revenue:** **\$425,691.11** (**\$294.19** average CLV)
- **Overall 90-Day Churn Rate:** **77.0%**
- **Total Revenue at Risk (Churned Accounts):** **\$227,588.96**

### 2. Pareto Concentration in RFM Segments
| RFM Segment | Accounts | Share | Total Revenue | Avg CLV |
|---|---:|---:|---:|---:|
| **Champions** | 330 | 22.8% | **\$230,914.96** (54.2%) | **\$699.74** |
| **Loyal Customers** | 292 | 20.2% | \$82,121.93 | \$281.24 |
| **At-Risk High Spenders** | 201 | 13.9% | **\$54,946.59** | \$273.37 |
| **Hibernating / Churned** | 448 | 31.0% | \$43,427.49 | \$96.94 |
| **Promising Newcomers** | 89 | 6.2% | \$7,261.26 | \$81.59 |
| **Bargain Hunters** | 87 | 6.0% | \$7,018.88 | \$80.68 |

### 3. The Month-1 Retention Cliff (`data/cohort_retention_matrix.csv`)
- **Month 0:** **90.3%** average cohort purchasing activity across the 14 cohorts (`2024-01` to `2025-02`).
- **Month 1:** Drops sharply to **30.4%** average retention (**-59.9 percentage points**).
- **Month 2 & 3:** Stabilizes around **25.3%** (Month 2) and **22.6%** (Month 3).

---

## 🗄️ Verified SQL Query Results

Running `python3 scripts/run_sql_analytics.py` executes live SQLite CTE and `NTILE(5)` window-function queries directly against `raw_customers.csv` and `raw_orders.csv`:

```text
=== SQL: Acquisition Channel Performance ===
Referral         |  289 users | Churn  65.1% | Avg LTV $ 423.04 | Rev $122,258.66
Organic Search   |  491 users | Churn  74.3% | Avg LTV $ 323.25 | Rev $158,713.95
Email Campaign   |  242 users | Churn  72.3% | Avg LTV $ 286.44 | Rev $ 69,319.57
Paid Social      |  425 users | Churn  90.8% | Avg LTV $ 177.41 | Rev $ 75,398.93

=== SQL (NTILE Window Functions): RFM Behavioral Segments ===
Champions                |  367 users | Avg CLV $ 666.72 | Rev $244,686.68 | Avg Recency 58.3d
Loyal Customers          |  271 users | Avg CLV $ 270.06 | Rev $ 73,185.68 | Avg Recency 165.9d
At-Risk High Spenders    |  229 users | Avg CLV $ 273.74 | Rev $ 62,687.40 | Avg Recency 369.3d
Hibernating / Churned    |  414 users | Avg CLV $  80.54 | Rev $ 33,342.73 | Avg Recency 356.3d
Promising Newcomers      |   85 users | Avg CLV $  74.90 | Rev $  6,366.43 | Avg Recency 152.2d
Bargain Hunters          |   81 users | Avg CLV $  66.94 | Rev $  5,422.19 | Avg Recency 359.6d
```

*(Note: SQL `NTILE(5)` distributes tied frequency/recency rows evenly across 5 buckets, whereas Python `src/rfm_analysis.py` applies strict `>` cutoff quantiles—both confirm the same Pareto concentration and channel ranking.)*

---

## 🚀 Actionable Business Recommendations

1. **Reallocate Marginal Paid Social Spend to Referral:** **Referral** delivers **2.38x higher LTV** (**\$423.04** vs. **\$177.41**) and **25.7 percentage points lower churn** (**65.1%** vs. **90.8%**) than Paid Social.
2. **Launch Day-21 Second-Purchase Onboarding:** Addressing the **90.3% → 30.4%** Month-0-to-Month-1 cliff protects long-term cohort compounding.
3. **Winback Campaign for 201 At-Risk High Spenders:** Targeting this **\$54,946.59** historical spend pool at a conservative **20% recovery rate** with a **10% margin-protected discount** projects **\$9,890.39** in net recovered revenue (adjustable live in Dashboard Tab 4).
4. **VIP Retention Tier for 330 Champions:** Protect the **22.8%** of customers generating **54.2% (\$230,914.96)** of total revenue.

---

## 📂 Folder Structure

```text
customer-lifecycle-retention-analytics/
├── assets/
│   └── retention_dashboard_overview.png  # Data-verified visual overview
├── dashboard/
│   └── app.py                            # Interactive Streamlit + Plotly BI dashboard
├── data/
│   ├── raw_customers.csv                 # 1,500 customer records & acquisition metadata
│   ├── raw_orders.csv                    # 4,969 order records (Completed & Cancelled)
│   ├── customer_rfm_segments.csv         # Scored customer RFM profiles & personas
│   ├── cohort_retention_matrix.csv       # 14-cohort retention matrix (M+0 to M+12)
│   └── executive_metrics_summary.json    # Aggregated KPI & segment summary
├── notebooks/
│   └── customer_retention_eda.ipynb      # Exploratory data analysis notebook
├── reports/
│   └── EXECUTIVE_BUSINESS_REPORT.md      # Formal executive findings & strategy report
├── scripts/
│   ├── generate_dataset.py               # Reproducible synthetic dataset generator
│   ├── run_full_pipeline.py              # Full Python ETL + RFM + Cohort runner
│   └── run_sql_analytics.py              # Live SQLite CTE & NTILE(5) query runner
├── sql/
│   └── 01_cohort_and_rfm_analytics.sql   # Warehouse SQL (PostgreSQL/Snowflake/BigQuery)
├── src/
│   ├── data_pipeline.py                  # Schema validation & feature engineering
│   ├── rfm_analysis.py                   # RFM quantile scoring & persona rules
│   ├── cohort_analysis.py                # Monthly cohort retention calculator
│   └── churn_insights.py                 # Channel & segment churn diagnostics
├── tests/
│   └── test_analytics_pipeline.py        # Unit, reconciliation & SQL integration tests
├── requirements.txt
└── README.md
```

---

## 🛠️ Installation & Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/anupmakumari2023-ship-it/customer-lifecycle-retention-analytics.git
cd customer-lifecycle-retention-analytics
```

### 2. Create Virtual Environment & Install Dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Python Pipeline & Live SQL Analytics
*(Uses Python standard library—runs even without optional visualization packages!)*
```bash
python3 scripts/run_full_pipeline.py
python3 scripts/run_sql_analytics.py
```

### 4. Launch the Interactive Streamlit Dashboard
```bash
streamlit run dashboard/app.py
```
Open `http://localhost:8501` to filter by **Channel, Region, and Device**, inspect the **Cohort Retention Heatmap**, explore **RFM & CLV distributions**, export filtered CSV segments, and run the **Churn Prevention Simulator**.

---

## 🧪 Testing & Verification

Run the automated unit, dataset reconciliation, and SQLite query test suite:
```bash
python3 tests/test_analytics_pipeline.py
```
All 5 test cases verify schema handling, empty-input guards, RFM bounds, JSON/CSV metric reconciliation, and SQLite `NTILE(5)` query totals (`Ran 5 tests ... OK`).

---

## 👩‍💻 Author & Contact

**Anupma Kumari**  
*B.Tech in Computer Science and Business Systems, Vellore Institute of Technology (VIT)*  
- **GitHub:** [@anupmakumari2023-ship-it](https://github.com/anupmakumari2023-ship-it)
- **Email:** [kanupma93@gmail.com](mailto:kanupma93@gmail.com)
- **Academic Email:** [anupma.kumari2023@vitstudent.ac.in](mailto:anupma.kumari2023@vitstudent.ac.in)

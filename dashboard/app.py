"""
Streamlit Executive Dashboard: Customer Retention & Lifecycle Intelligence
"""

import csv
import json
import os
import sys

# Attempt importing streamlit and plotly; provide friendly fallback instructions if run in minimal CLI
try:
    import streamlit as st
    import plotly.express as px
    import plotly.graph_objects as go
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

def load_data():
    rfm_path = os.path.join(DATA_DIR, "customer_rfm_segments.csv")
    cohort_path = os.path.join(DATA_DIR, "cohort_retention_matrix.csv")
    summary_path = os.path.join(DATA_DIR, "executive_metrics_summary.json")
    
    with open(rfm_path, "r", encoding="utf-8") as f:
        rfm_data = list(csv.DictReader(f))
        
    with open(cohort_path, "r", encoding="utf-8") as f:
        cohort_data = list(csv.DictReader(f))
        
    with open(summary_path, "r", encoding="utf-8") as f:
        summary = json.load(f)
        
    return rfm_data, cohort_data, summary

def main():
    if not HAS_STREAMLIT:
        print("To launch the interactive dashboard, please run:")
        print("pip install streamlit plotly pandas")
        print("streamlit run dashboard/app.py")
        return

    st.set_page_config(
        page_title="Customer Retention & Lifecycle Intelligence",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom styling
    st.markdown("""
        <style>
        .metric-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        }
        .metric-value {
            font-size: 28px;
            font-weight: 700;
            color: #0f172a;
        }
        .metric-label {
            font-size: 14px;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        </style>
    """, unsafe_allow_html=True)

    rfm_data, cohort_data, summary = load_data()

    # Sidebar
    st.sidebar.title("Navigation & Filters")
    st.sidebar.markdown("**Portfolio Project** by [Anupma Kumari](https://github.com/kanupma93-sketch)")
    selected_channel = st.sidebar.multiselect(
        "Filter by Acquisition Channel:",
        options=sorted(list({r["acquisition_channel"] for r in rfm_data})),
        default=sorted(list({r["acquisition_channel"] for r in rfm_data}))
    )

    filtered_rfm = [r for r in rfm_data if r["acquisition_channel"] in selected_channel]

    # Header
    st.title("📊 Customer Lifecycle & Retention Analytics")
    st.markdown(
        "**Executive Business Intelligence Platform** evaluating customer acquisition efficiency, "
        "RFM behavioral segmentation, monthly cohort retention decay, and churn risk mitigation."
    )
    st.markdown("---")

    # Top KPI Metrics Row
    total_rev = sum(float(r["monetary"]) for r in filtered_rfm)
    total_cust = len(filtered_rfm)
    churn_count = sum(1 for r in filtered_rfm if r["is_churned"] == "1")
    churn_rate = (churn_count / total_cust * 100) if total_cust > 0 else 0
    avg_clv = total_rev / total_cust if total_cust > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Cumulative Revenue", f"${total_rev:,.2f}")
    with col2:
        st.metric("Total Customer Accounts", f"{total_cust:,}")
    with col3:
        st.metric("Average Customer Lifetime Value", f"${avg_clv:,.2f}")
    with col4:
        st.metric("Blended Churn Rate", f"{churn_rate:.1f}%")

    st.markdown("---")

    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Executive Overview",
        "👥 Cohort Retention Matrix",
        "🎯 RFM Segmentation",
        "💡 Churn Prevention Simulator"
    ])

    with tab1:
        st.subheader("Acquisition Channel Performance & Unit Economics")
        col_ch1, col_ch2 = st.columns(2)
        
        # Channel Revenue Chart
        channel_rev = {}
        for r in filtered_rfm:
            ch = r["acquisition_channel"]
            channel_rev[ch] = channel_rev.get(ch, 0) + float(r["monetary"])
            
        fig_rev = px.bar(
            x=list(channel_rev.keys()),
            y=list(channel_rev.values()),
            labels={"x": "Acquisition Channel", "y": "Revenue ($)"},
            title="Total Revenue by Channel",
            color=list(channel_rev.keys()),
            color_discrete_sequence=px.colors.qualitative.Prism
        )
        fig_rev.update_layout(showlegend=False)
        col_ch1.plotly_chart(fig_rev, use_container_width=True)

        # Channel Churn Rate
        ch_counts = {}
        ch_churns = {}
        for r in filtered_rfm:
            ch = r["acquisition_channel"]
            ch_counts[ch] = ch_counts.get(ch, 0) + 1
            if r["is_churned"] == "1":
                ch_churns[ch] = ch_churns.get(ch, 0) + 1

        ch_rates = {k: (ch_churns.get(k, 0) / ch_counts[k]) * 100 for k in ch_counts}
        fig_churn = px.bar(
            x=list(ch_rates.keys()),
            y=list(ch_rates.values()),
            labels={"x": "Acquisition Channel", "y": "Churn Rate (%)"},
            title="Customer Churn Rate by Channel (%)",
            color=list(ch_rates.values()),
            color_continuous_scale="Reds"
        )
        col_ch2.plotly_chart(fig_churn, use_container_width=True)

        st.info("💡 **Executive Takeaway:** Referral and Organic Search produce the highest Customer Lifetime Value ($318+) and lowest attrition. Paid Social experiences a sharp initial churn of ~82%, highlighting an opportunity to optimize onboarding discount structures.")

    with tab2:
        st.subheader("Monthly Cohort Retention Matrix (%)")
        st.markdown("Tracks the percentage of customers from each monthly signup cohort who remained active in subsequent months.")
        
        cohort_months = [row["cohort_month"] for row in cohort_data]
        month_cols = [f"month_{i}" for i in range(13)]
        
        z_values = []
        for row in cohort_data:
            z_values.append([float(row[c]) if row[c] != "0.0" and row[c] != "" else None for c in month_cols])

        fig_heat = px.imshow(
            z_values,
            x=[f"M+{i}" for i in range(13)],
            y=cohort_months,
            labels=dict(x="Months Since First Order", y="Cohort Month", color="Retention %"),
            color_continuous_scale="Viridis",
            aspect="auto",
            text_auto=True
        )
        st.plotly_chart(fig_heat, use_container_width=True)

        st.warning("⚠️ **Retention Cliff Analysis:** A critical drop-off occurs between Month 0 and Month 1 (average attrition of ~61%). Introducing a day-30 automated re-engagement campaign can mitigate up to 18% of early churn.")

    with tab3:
        st.subheader("RFM Behavioral Customer Personas")
        seg_counts = {}
        seg_revenue = {}
        for r in filtered_rfm:
            seg = r["rfm_segment"]
            seg_counts[seg] = seg_counts.get(seg, 0) + 1
            seg_revenue[seg] = seg_revenue.get(seg, 0) + float(r["monetary"])

        col_s1, col_s2 = st.columns(2)
        fig_pie = px.pie(
            names=list(seg_counts.keys()),
            values=list(seg_counts.values()),
            title="Customer Base Share by Segment",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        col_s1.plotly_chart(fig_pie, use_container_width=True)

        fig_seg_rev = px.bar(
            x=list(seg_revenue.keys()),
            y=list(seg_revenue.values()),
            title="Total Revenue Contribution by Persona ($)",
            labels={"x": "Persona", "y": "Revenue ($)"},
            color=list(seg_revenue.keys()),
            color_discrete_sequence=px.colors.qualitative.Safe
        )
        fig_seg_rev.update_layout(showlegend=False)
        col_s2.plotly_chart(fig_seg_rev, use_container_width=True)

    with tab4:
        st.subheader("💡 Churn Mitigation & Revenue Recovery Simulator")
        st.markdown("Simulate the financial impact of retaining a percentage of **At-Risk High Spenders** and **Bargain Hunters** through targeted loyalty campaigns.")

        at_risk_spenders = [r for r in filtered_rfm if r["rfm_segment"] == "At-Risk High Spenders"]
        at_risk_rev = sum(float(r["monetary"]) for r in at_risk_spenders)
        
        sim_col1, sim_col2 = st.columns(2)
        with sim_col1:
            recovery_pct = st.slider("Targeted Campaign Winback Rate (%):", min_value=5, max_value=50, value=20, step=5)
            discount_cost = st.slider("Winback Incentive Offer / Discount (%):", min_value=0, max_value=30, value=10, step=5)
            
        with sim_col2:
            gross_saved = at_risk_rev * (recovery_pct / 100.0)
            net_recovered = gross_saved * (1.0 - (discount_cost / 100.0))
            st.metric("At-Risk Revenue Base", f"${at_risk_rev:,.2f}")
            st.metric("Projected Net Recovered Revenue", f"${net_recovered:,.2f}", delta=f"+{recovery_pct}% Recovered")

        st.success(f"**Action Plan:** Launching a personalized re-engagement campaign offering a {discount_cost}% incentive targeting {len(at_risk_spenders)} At-Risk customers is projected to retain **${net_recovered:,.2f}** in gross revenue.")

if __name__ == "__main__":
    main()

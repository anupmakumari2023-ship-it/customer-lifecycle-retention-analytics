"""
Streamlit Executive Dashboard: Customer Retention & Lifecycle Intelligence.
"""

import csv
import io
import json
import os

try:
    import streamlit as st
    import plotly.express as px
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_data():
    """Load precomputed RFM, cohort matrix, and executive summary artifacts."""
    rfm_path = os.path.join(DATA_DIR, "customer_rfm_segments.csv")
    cohort_path = os.path.join(DATA_DIR, "cohort_retention_matrix.csv")
    summary_path = os.path.join(DATA_DIR, "executive_metrics_summary.json")

    for path in (rfm_path, cohort_path, summary_path):
        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Missing data artifact '{path}'. Run `python3 scripts/run_full_pipeline.py` first."
            )

    with open(rfm_path, "r", encoding="utf-8") as f:
        rfm_data = list(csv.DictReader(f))

    with open(cohort_path, "r", encoding="utf-8") as f:
        cohort_data = list(csv.DictReader(f))

    with open(summary_path, "r", encoding="utf-8") as f:
        summary = json.load(f)

    return rfm_data, cohort_data, summary


def build_csv_bytes(rows):
    """Serialize filtered customer segment rows into downloadable UTF-8 CSV bytes."""
    if not rows:
        return b""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    if not HAS_STREAMLIT:
        print("To launch the interactive dashboard, run:")
        print("pip install -r requirements.txt")
        print("streamlit run dashboard/app.py")
        return

    st.set_page_config(
        page_title="Customer Retention & Lifecycle Intelligence",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    try:
        rfm_data, cohort_data, _summary = load_data()
    except FileNotFoundError as exc:
        st.error(str(exc))
        st.stop()

    # Sidebar Filters
    st.sidebar.title("Navigation & Filters")
    st.sidebar.markdown(
        "**Portfolio Project** by [Anupma Kumari](https://github.com/anupmakumari2023-ship-it)"
    )

    all_channels = sorted({r["acquisition_channel"] for r in rfm_data})
    all_regions = sorted({r["region"] for r in rfm_data})
    all_devices = sorted({r["device"] for r in rfm_data})

    selected_channel = st.sidebar.multiselect(
        "Acquisition Channel:", options=all_channels, default=all_channels
    )
    selected_region = st.sidebar.multiselect(
        "Region:", options=all_regions, default=all_regions
    )
    selected_device = st.sidebar.multiselect(
        "Device:", options=all_devices, default=all_devices
    )

    filtered_rfm = [
        r
        for r in rfm_data
        if r["acquisition_channel"] in selected_channel
        and r["region"] in selected_region
        and r["device"] in selected_device
    ]

    st.title("📊 Customer Lifecycle & Retention Analytics")
    st.markdown(
        "**Executive Business Intelligence Platform** evaluating customer acquisition efficiency, "
        "RFM behavioral segmentation, monthly cohort retention decay, and churn risk mitigation."
    )
    st.markdown("---")

    if not filtered_rfm:
        st.warning("No customer records match the selected filters. Adjust sidebar selections.")
        st.stop()

    # Dynamic Top KPI Metrics Row
    total_rev = sum(float(r["monetary"]) for r in filtered_rfm)
    total_cust = len(filtered_rfm)
    churn_count = sum(1 for r in filtered_rfm if r["is_churned"] == "1")
    churn_rate = (churn_count / total_cust * 100) if total_cust > 0 else 0.0
    avg_clv = total_rev / total_cust if total_cust > 0 else 0.0
    rev_at_risk = sum(float(r["monetary"]) for r in filtered_rfm if r["is_churned"] == "1")

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Cumulative Revenue", f"${total_rev:,.2f}")
    col2.metric("Active / Analyzed Accounts", f"{total_cust:,}")
    col3.metric("Avg Customer LTV", f"${avg_clv:,.2f}")
    col4.metric("90-Day Churn Rate", f"{churn_rate:.1f}%")
    col5.metric("Revenue at Risk", f"${rev_at_risk:,.2f}")

    st.sidebar.markdown("---")
    st.sidebar.download_button(
        label="⬇️ Export Filtered Segments (CSV)",
        data=build_csv_bytes(filtered_rfm),
        file_name="filtered_customer_rfm_segments.csv",
        mime="text/csv",
    )

    st.markdown("---")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Acquisition & Channel Economics",
        "👥 Cohort Retention Matrix",
        "🎯 RFM Segmentation",
        "💡 Churn Prevention Simulator",
    ])

    with tab1:
        st.subheader("Acquisition Channel Performance & Unit Economics")
        ch_stats = {}
        for r in filtered_rfm:
            ch = r["acquisition_channel"]
            if ch not in ch_stats:
                ch_stats[ch] = {"customers": 0, "churned": 0, "revenue": 0.0}
            ch_stats[ch]["customers"] += 1
            ch_stats[ch]["revenue"] += float(r["monetary"])
            if r["is_churned"] == "1":
                ch_stats[ch]["churned"] += 1

        ch_rows = []
        for ch, s in ch_stats.items():
            cnt = s["customers"]
            ch_rows.append({
                "Channel": ch,
                "Customers": cnt,
                "Total Revenue ($)": round(s["revenue"], 2),
                "Avg LTV ($)": round(s["revenue"] / cnt, 2) if cnt else 0.0,
                "Churn Rate (%)": round((s["churned"] / cnt) * 100, 1) if cnt else 0.0,
            })
        ch_rows.sort(key=lambda x: x["Avg LTV ($)"], reverse=True)

        col_ch1, col_ch2 = st.columns(2)
        fig_rev = px.bar(
            ch_rows,
            x="Channel",
            y="Total Revenue ($)",
            title="Total Revenue by Acquisition Channel",
            color="Channel",
            text_auto="$.2s",
            color_discrete_sequence=px.colors.qualitative.Prism,
        )
        fig_rev.update_layout(showlegend=False)
        col_ch1.plotly_chart(fig_rev, use_container_width=True)

        fig_churn = px.bar(
            ch_rows,
            x="Channel",
            y="Churn Rate (%)",
            title="90-Day Churn Rate by Channel (%)",
            color="Churn Rate (%)",
            text_auto=".1f",
            color_continuous_scale="Reds",
        )
        col_ch2.plotly_chart(fig_churn, use_container_width=True)

        st.dataframe(ch_rows, use_container_width=True, hide_index=True)

        best_ch = ch_rows[0]
        worst_ch = max(ch_rows, key=lambda x: x["Churn Rate (%)"])
        st.info(
            f"💡 **Channel Takeaway (Filtered View):** **{best_ch['Channel']}** leads in unit economics "
            f"with **${best_ch['Avg LTV ($)']:,.2f}** average LTV and **{best_ch['Churn Rate (%)']}%** churn, "
            f"whereas **{worst_ch['Channel']}** shows the highest attrition at **{worst_ch['Churn Rate (%)']}%** "
            f"(${worst_ch['Avg LTV ($)']:,.2f} avg LTV)."
        )

    with tab2:
        st.subheader("Monthly Cohort Retention Matrix (%)")
        st.markdown(
            "Percentage of each monthly signup cohort (`2024-01` to `2025-02`) completing orders in subsequent months."
        )

        cohort_months = [row["cohort_month"] for row in cohort_data]
        month_cols = [f"month_{i}" for i in range(13)]
        z_values = [
            [float(row[c]) if row[c] not in ("0.0", "") else None for c in month_cols]
            for row in cohort_data
        ]

        fig_heat = px.imshow(
            z_values,
            x=[f"M+{i}" for i in range(13)],
            y=cohort_months,
            labels=dict(x="Months Since Signup", y="Cohort Month", color="Retention %"),
            color_continuous_scale="Viridis",
            aspect="auto",
            text_auto=True,
        )
        st.plotly_chart(fig_heat, use_container_width=True)

        avg_m0 = sum(float(r["month_0"]) for r in cohort_data) / len(cohort_data)
        avg_m1 = sum(float(r["month_1"]) for r in cohort_data) / len(cohort_data)
        avg_m2 = sum(float(r["month_2"]) for r in cohort_data[:-2]) / max(len(cohort_data) - 2, 1)
        drop_pts = avg_m0 - avg_m1
        st.warning(
            f"⚠️ **Retention Cliff Analysis:** Across the {len(cohort_data)} cohorts, average activity drops "
            f"from **{avg_m0:.1f}%** in Month 0 to **{avg_m1:.1f}%** in Month 1 (**-{drop_pts:.1f} percentage points**), "
            f"stabilizing near **{avg_m2:.1f}%** by Month 2. Onboarding & day-21 winback flows should focus on driving the second purchase."
        )

    with tab3:
        st.subheader("RFM Behavioral Customer Personas & CLV Distribution")
        seg_stats = {}
        for r in filtered_rfm:
            seg = r["rfm_segment"]
            if seg not in seg_stats:
                seg_stats[seg] = {"count": 0, "revenue": 0.0}
            seg_stats[seg]["count"] += 1
            seg_stats[seg]["revenue"] += float(r["monetary"])

        seg_rows = [
            {
                "Segment": seg,
                "Customers": s["count"],
                "Share (%)": round((s["count"] / total_cust) * 100, 1),
                "Total Revenue ($)": round(s["revenue"], 2),
                "Avg CLV ($)": round(s["revenue"] / s["count"], 2),
            }
            for seg, s in seg_stats.items()
        ]
        seg_rows.sort(key=lambda x: x["Total Revenue ($)"], reverse=True)

        col_s1, col_s2 = st.columns(2)
        fig_pie = px.pie(
            seg_rows,
            names="Segment",
            values="Customers",
            title="Customer Base Share by RFM Persona",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Pastel,
        )
        col_s1.plotly_chart(fig_pie, use_container_width=True)

        fig_seg_rev = px.bar(
            seg_rows,
            x="Segment",
            y="Total Revenue ($)",
            title="Total Revenue Contribution by Persona ($)",
            color="Segment",
            text_auto="$.2s",
            color_discrete_sequence=px.colors.qualitative.Safe,
        )
        fig_seg_rev.update_layout(showlegend=False)
        col_s2.plotly_chart(fig_seg_rev, use_container_width=True)

        clv_values = [float(r["monetary"]) for r in filtered_rfm]
        fig_hist = px.histogram(
            x=clv_values,
            nbins=30,
            labels={"x": "Customer Lifetime Spend ($)", "y": "Number of Customers"},
            title="Customer Lifetime Value (CLV) Distribution",
            color_discrete_sequence=["#0284c7"],
        )
        st.plotly_chart(fig_hist, use_container_width=True)
        st.dataframe(seg_rows, use_container_width=True, hide_index=True)

    with tab4:
        st.subheader("💡 Churn Mitigation & Revenue Recovery Simulator")
        st.markdown(
            "Simulate net revenue recovery from targeting **At-Risk High Spenders** with tailored retention campaigns."
        )

        at_risk_spenders = [r for r in filtered_rfm if r["rfm_segment"] == "At-Risk High Spenders"]
        at_risk_rev = sum(float(r["monetary"]) for r in at_risk_spenders)

        sim_col1, sim_col2 = st.columns(2)
        with sim_col1:
            recovery_pct = st.slider(
                "Targeted Campaign Winback Rate (%):", min_value=5, max_value=50, value=20, step=5
            )
            discount_cost = st.slider(
                "Winback Incentive Offer / Discount (%):", min_value=0, max_value=30, value=10, step=5
            )

        with sim_col2:
            gross_saved = at_risk_rev * (recovery_pct / 100.0)
            net_recovered = gross_saved * (1.0 - (discount_cost / 100.0))
            st.metric("At-Risk High Spender Historical Revenue", f"${at_risk_rev:,.2f}")
            st.metric(
                "Projected Net Recovered Revenue",
                f"${net_recovered:,.2f}",
                delta=f"{recovery_pct}% Winback ({int(len(at_risk_spenders) * recovery_pct / 100)} accounts)",
            )

        st.success(
            f"**Action Plan:** Targeting **{len(at_risk_spenders)}** At-Risk High Spenders with a "
            f"**{discount_cost}%** incentive at a **{recovery_pct}%** winback rate is projected to retain "
            f"**${net_recovered:,.2f}** in net historical revenue value."
        )


if __name__ == "__main__":
    main()

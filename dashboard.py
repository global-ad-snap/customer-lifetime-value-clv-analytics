import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="CLV Executive Dashboard", layout="wide")

# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------
st.title("Customer Lifetime Value Executive Dashboard")

uploaded_file = st.file_uploader(
    "Upload CLV dataset (CSV)",
    type=["csv"]
)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "processed" / "clv_summary.csv"

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

if uploaded_file:
    clv_summary = pd.read_csv(uploaded_file)
else:
    if DATA_PATH.exists():
        clv_summary = load_data(DATA_PATH)
    else:
        st.error(f"Dataset not found at: {DATA_PATH}")
        st.stop()

st.caption(
    "Required column: 'clv'. Optional columns: 'CustomerID', 'clv_segment'."
)

# --------------------------------------------------
# BASIC VALIDATION
# --------------------------------------------------
if "clv" not in clv_summary.columns:
    st.error("Dataset must contain a 'clv' column.")
    st.stop()

clv_summary["clv"] = pd.to_numeric(clv_summary["clv"], errors="coerce")
clv_summary = clv_summary.dropna(subset=["clv"])

# --------------------------------------------------
# DATA QUALITY SUMMARY
# --------------------------------------------------
st.header("Data Quality Summary")

missing_pct = clv_summary.isna().mean() * 100
outlier_cutoff = clv_summary["clv"].quantile(0.99)
outlier_pct = (clv_summary["clv"] > outlier_cutoff).mean() * 100

col1, col2, col3 = st.columns(3)

col1.metric("Dataset Size", len(clv_summary))
col2.metric("Average Missing %", f"{missing_pct.mean():.2f}%")
col3.metric("Top 1% CLV Outliers", f"{outlier_pct:.2f}%")

# --------------------------------------------------
# EXECUTIVE KPIs
# --------------------------------------------------
st.header("Executive KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", len(clv_summary))
col2.metric("Average CLV", f"{clv_summary['clv'].mean():,.2f}")
col3.metric("Median CLV", f"{clv_summary['clv'].median():,.2f}")
col4.metric("Total CLV Value", f"{clv_summary['clv'].sum():,.0f}")

st.caption(
    "CLV reflects modeled lifetime value over the historical transaction horizon."
)

# --------------------------------------------------
# CLV DISTRIBUTION
# --------------------------------------------------
st.header("Customer Value Distribution")

use_log = st.checkbox("Log-scale distribution", value=True)
trim_outliers = st.checkbox("Trim top 1% outliers (visual only)", value=False)

plot_df = clv_summary.copy()

if trim_outliers:
    plot_df = plot_df[plot_df["clv"] <= outlier_cutoff]

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(plot_df["clv"], bins=50, edgecolor="black")

if use_log:
    ax.set_xscale("log")

ax.set_title("CLV Distribution")
ax.set_xlabel("Customer Lifetime Value")
ax.set_ylabel("Customer Count")

st.pyplot(fig)

# --------------------------------------------------
# CUSTOMER SEGMENTATION
# --------------------------------------------------
if "clv_segment" in clv_summary.columns:
    st.header("Customer Segmentation")

    seg_counts = (
        clv_summary["clv_segment"]
        .value_counts()
        .sort_index()
    )

    st.bar_chart(seg_counts)

st.subheader("Segment Strategy Guidance")

strategy_df = pd.DataFrame({
    "Segment": ["High CLV", "Medium CLV", "Low CLV"],
    "Recommended Action": [
        "Retention priority and premium servicing",
        "Upsell and cross-sell targeting",
        "Cost-efficient automation strategy"
    ],
    "Risk Consideration": [
        "Over-servicing margin risk",
        "Uncertain uplift elasticity",
        "Low ROI potential"
    ]
})

st.table(strategy_df)

# --------------------------------------------------
# TOP CUSTOMERS
# --------------------------------------------------
st.header("Top High-Value Customers")

st.dataframe(
    clv_summary.sort_values("clv", ascending=False).head(20),
    use_container_width=True
)

# --------------------------------------------------
# RETENTION SCENARIO SIMULATION
# --------------------------------------------------
st.header("Retention Scenario Simulation")

retention_rate = st.slider(
    "Expected Retention Conversion Rate",
    0.1, 0.9, 0.4, 0.05
)

gross_margin = st.slider(
    "Gross Margin %",
    0.1, 0.9, 0.6, 0.05
)

simulated_profit = (
    clv_summary["clv"] *
    retention_rate *
    gross_margin
)

st.metric(
    "Estimated Campaign Profit",
    f"{simulated_profit.sum():,.0f}"
)

st.caption(
    "Profit simulation assumes margin-adjusted CLV and uniform response probability."
)

# --------------------------------------------------
# CAC SENSITIVITY ANALYSIS
# --------------------------------------------------
st.header("Customer Acquisition Cost Sensitivity")

cac = st.slider("Customer Acquisition Cost (CAC)", 1, 50, 10)
retention_cost = st.slider("Retention Cost per Customer", 0, 30, 5)

net_clv = (
    clv_summary["clv"]
    - cac
    - retention_cost
)

st.metric(
    "Average Net CLV",
    f"{net_clv.mean():,.2f}"
)

# --------------------------------------------------
# BUDGET ALLOCATION SIMULATION
# --------------------------------------------------
st.header("Budget Allocation Simulation")

total_budget = st.number_input(
    "Total Marketing Budget",
    value=10000
)

if "clv_segment" in clv_summary.columns:

    budget_df = pd.DataFrame({
        "clv_segment": clv_summary["clv_segment"],
        "simulated_profit": simulated_profit
    })

    segment_profit = (
        budget_df
        .groupby("clv_segment")["simulated_profit"]
        .mean()
        .reset_index()
    )

    if segment_profit["simulated_profit"].sum() > 0:

        segment_profit["budget_share"] = (
            segment_profit["simulated_profit"]
            / segment_profit["simulated_profit"].sum()
        )

        segment_profit["recommended_budget"] = (
            segment_profit["budget_share"] * total_budget
        )

        st.bar_chart(
            segment_profit.set_index("clv_segment")["recommended_budget"]
        )

st.caption(
    "Budget allocation derived from segment-level expected profit contribution."
)

# --------------------------------------------------
# ASSUMPTIONS & LIMITATIONS
# --------------------------------------------------
st.header("Assumptions & Limitations")

st.markdown("""
**Key Assumptions**

- CAC and retention costs are simulated due to absence of marketing cost data.
- Retention probability assumed uniform across customer segments.
- CLV reflects modeled lifetime value over available transaction history.
- Outliers defined as top 1% for visualization stability only and not removed from KPI calculations.

**Limitations**

- No cohort-based retention modeling.
- No channel attribution data.
- No audited financial cost structure.
- Simulations are directional and intended for strategic planning.

This dashboard is designed for revenue strategy simulation and demonstration purposes, not audited financial reporting.
""")

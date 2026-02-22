import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="CLV Executive Dashboard", layout="wide")

# --------------------------------------------------
# DATA LOADING (Robust path handling)
# --------------------------------------------------
st.title("Customer Lifetime Value Dashboard")

uploaded_file = st.file_uploader(
    "Upload CLV dataset (CSV)",
    type=["csv"]
)

# Resolve fallback dataset path safely
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "processed" / "clv_summary.csv"

if uploaded_file:
    clv_summary = pd.read_csv(uploaded_file)
else:
    if DATA_PATH.exists():
        clv_summary = pd.read_csv(DATA_PATH)
    else:
        st.error(f"Dataset not found at: {DATA_PATH}")
        st.stop()

st.caption(
    "Required columns: clv (required), "
    "CustomerID and clv_segment optional."
)

# --------------------------------------------------
# BASIC VALIDATION
# --------------------------------------------------
if "clv" not in clv_summary.columns:
    st.error("Dataset must contain a 'clv' column.")
    st.stop()

clv_summary["clv"] = pd.to_numeric(clv_summary["clv"], errors="coerce")
clv_summary = clv_summary.dropna(subset=["clv"])

st.header("Data Quality Summary")

missing_pct = clv_summary.isna().mean() * 100
outlier_pct = (
    (clv_summary["clv"] > clv_summary["clv"].quantile(0.99))
    .mean() * 100
)

col1, col2, col3 = st.columns(3)

col1.metric("Dataset Size", len(clv_summary))
col2.metric("Avg Missing %", f"{missing_pct.mean():.2f}%")
col3.metric("High CLV Outliers", f"{outlier_pct:.2f}%")


# --------------------------------------------------
# EXECUTIVE KPIs
# --------------------------------------------------
st.markdown("## Executive KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", len(clv_summary))
col2.metric("Average CLV", f"{clv_summary['clv'].mean():,.2f}")
col3.metric("Median CLV", f"{clv_summary['clv'].median():,.2f}")
col4.metric("Total CLV Value", f"{clv_summary['clv'].sum():,.0f}")

st.caption(
    "CLV estimated over available dataset horizon. "
    "Interpretation depends on transaction history coverage."
)


# --------------------------------------------------
# CLV DISTRIBUTION
# --------------------------------------------------
st.header("Customer Value Distribution")

st.checkbox("Log-scale distribution", value=True, key="log_scale")
trim_outliers = st.checkbox("Trim top 1% outliers", value=False)

plot_df = clv_summary.copy()

if trim_outliers:
    cutoff = plot_df["clv"].quantile(0.99)
    plot_df = plot_df[plot_df["clv"] <= cutoff]

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(plot_df["clv"], bins=50, edgecolor="black")

if st.session_state.log_scale:
    ax.set_xscale("log")

ax.set_title("CLV Distribution", fontsize=12)
ax.set_xlabel("CLV")
ax.set_ylabel("Customer Count")

st.pyplot(fig)


# --------------------------------------------------
# CUSTOMER SEGMENTS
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
        "Retention priority, premium service",
        "Upsell / cross-sell campaigns",
        "Cost control, automation focus"
    ],
    "Risk Note": [
        "Over-servicing cost risk",
        "Conversion uncertainty",
        "Low ROI potential"
    ]
})

st.table(strategy_df)


# --------------------------------------------------
# TOP CUSTOMERS TABLE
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

clv_summary["simulated_profit"] = (
    clv_summary["clv"] * retention_rate
)

st.metric(
    "Estimated Campaign Profit",
    f"{clv_summary['simulated_profit'].sum():,.0f}"
)


# --------------------------------------------------
# CAC SENSITIVITY ANALYSIS
# --------------------------------------------------
st.header("Customer Acquisition Cost Sensitivity")

cac = st.slider("Customer Acquisition Cost", 1, 50, 10)
retention_cost = st.slider("Retention Cost per Customer", 0, 30, 5)

clv_summary["net_clv"] = (
    clv_summary["clv"]
    - cac
    - retention_cost
)


st.metric(
    "Average Net CLV",
    f"{clv_summary['net_clv'].mean():,.2f}"
)


# --------------------------------------------------
# MARKETING BUDGET SIMULATION
# --------------------------------------------------
st.header("Budget Allocation Simulation")

total_budget = st.number_input(
    "Total Marketing Budget",
    value=10000
)

if "clv_segment" in clv_summary.columns:

    budget_df = (
        clv_summary
        .groupby("clv_segment")["simulated_profit"]
        .mean()
        .reset_index()
    )

    if budget_df["simulated_profit"].sum() > 0:

        budget_df["budget_share"] = (
            budget_df["simulated_profit"]
            / budget_df["simulated_profit"].sum()
        )

        budget_df["recommended_budget"] = (
            budget_df["budget_share"] * total_budget
        )

        st.bar_chart(
            budget_df.set_index("clv_segment")["recommended_budget"]
        )


# --------------------------------------------------
# TRANSPARENCY NOTE
# --------------------------------------------------
st.caption(
    "Budget allocation and CAC assumptions are simulated "
    "because marketing cost data is not present in the source dataset."
)


# --------------------------------------------------
# Assumptions & Limitations
# --------------------------------------------------
st.header("Assumptions & Limitations")

st.markdown("""
**Key Assumptions**

- CAC and retention costs are simulated due to missing marketing cost data.
- Retention conversion assumes uniform response across segments.
- CLV calculation period depends on dataset time coverage.

**Limitations**

- No cohort-level retention tracking.
- Marketing attribution not available.
- Dataset may contain historical bias or outliers.

This dashboard is for strategic simulation, not audited financial reporting.
""")

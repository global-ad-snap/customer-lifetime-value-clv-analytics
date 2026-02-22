# 📊 Customer Lifetime Value Prediction & Profit Optimization
### End-to-End Revenue Intelligence Framework for Customer Strategy

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/pandas-Data%20Analysis-brightgreen.svg)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-orange.svg)](https://numpy.org/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-ML%20Framework-yellow.svg)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Gradient%20Boosting-red.svg)](https://xgboost.ai/)
[![Lifetimes](https://img.shields.io/badge/Lifetimes-CLV%20Modeling-purple.svg)](https://lifetimes.readthedocs.io/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-blueviolet.svg)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Viz-teal.svg)](https://seaborn.pydata.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard%20App-ff4b4b.svg)](https://streamlit.io/)


---

## 🚀 Live Interactive Dashboard

An executive-ready interactive dashboard has been developed using Streamlit to operationalize the CLV framework.

🔗 **Live Demo:** https://customer-lifetime-value-clv-analytics-globaladsnap.streamlit.app/

The dashboard enables real-time exploration of:
- Customer lifetime value distribution  
- Revenue concentration  
- Retention ROI simulation  
- Budget allocation scenarios  


---

## Executive Summary

This project presents an end-to-end Customer Lifetime Value (CLV) intelligence framework designed to transform customer analytics into capital allocation decisions. The framework integrates probabilistic modeling, machine learning prediction, and financial ROI simulation to support revenue protection, retention strategy, and marketing investment optimization.

The focus goes beyond predictive accuracy to measurable business value:

- Quantifying long-term customer profitability  
- Identifying high-value churn risks  
- Optimizing marketing and retention spending  
- Supporting executive decision-making through interpretable analytics  

This repository is structured as a **client-ready portfolio project** emphasizing transparency, reproducibility, and operational relevance.

---

## Business Problem

Organizations frequently face:

- Undifferentiated marketing spend across customers  
- Limited visibility into future customer value  
- Inefficient retention investment allocation  
- Weak forecasting of customer-driven revenue  

This project addresses these challenges through a structured CLV modeling and profit optimization pipeline.

---

## Core Business Value Delivered

### Strategic Impact Metrics

| Metric | Result |
|--------|-------|
| Revenue Concentration | Top ~20% customers generate ~67% of revenue |
| Predictive Performance | R² ≈ 0.93 (Gradient Boosting Model) |
| Segmentation Framework | Five-tier customer classification |
| Retention ROI Scenario | ~270% projected return |

> These results demonstrate material revenue concentration and retention sensitivity, supporting targeted capital deployment rather than uniform marketing allocation.
---

## Key Deliverables

- CLV prediction framework (probabilistic + machine learning hybrid)  
- Customer segmentation strategy for targeted marketing  
- ROI simulation for retention investment scenarios  
- Interactive executive dashboard (Streamlit)  
- Professional visualization suite for stakeholder communication  

---

## Project Structure

```
clv/
│
├── data/
│ ├── cleaned_transactions.csv
│ ├── clv_summary_enriched.csv
│ ├── clv_summary.csv
│ ├── customer_features_enriched.csv
│ ├── customer_features.csv
│ ├── model_validation_summary.csv
│ └── roi_summary.csv
│
├── notebooks/
│ ├── 01_data_preparation.ipynb
│ ├── 02_eda.ipynb
│ ├── 03_clv_modeling.ipynb
│ ├── 04_profit_optimization.ipynb
│ ├── 05_validation_model_governance.ipynb
│ └── 06_executive_reporting.ipynb
│
├── visuals/
├── dashboard.py
├── enhanced_visualizations.py
├── requirements.txt
├── LICENSE
└── README.md

```

---

## Methodology Overview

### 1. Data Preparation

- Transaction cleaning and normalization  
- Removal of returns and invalid entries  
- RFM feature engineering (Recency, Frequency, Monetary)  
- Customer-level aggregation  

This ensures reliable financial interpretation of customer behavior.

---

### 2. Exploratory Data Analysis

Key observations:

- Strong Pareto revenue concentration  
- Heterogeneous purchasing behavior across customers  
- Distinct retention opportunity segments  

These insights guide segmentation and ROI modeling.

---

### 3. CLV Modeling Strategy

#### Probabilistic Modeling

**BG/NBD + Gamma-Gamma Models**

- Predict purchase frequency and transaction value  
- Interpretable and widely accepted in industry  
- Useful baseline for customer behavior modeling  

#### Machine Learning Modeling

Models evaluated:

- Linear regression variants  
- Random forest  
- Gradient boosting  
- XGBoost (best performance)

Final approach combines:

- Interpretability (probabilistic models)  
- Predictive accuracy (machine learning)

---

### 4. Profit Optimization Framework

Customer tier strategy:

| Tier | Typical Strategy |
|------|----------------|
| VIP | Intensive retention investment |
| Premium | Upsell and loyalty development |
| Standard | Cost-efficient engagement |
| Basic | Automated marketing campaigns |
| At-Risk | Selective win-back campaigns |

This connects analytics outputs to business decision policies. The objective is to align retention spend with expected incremental lifetime value rather than customer volume.

---

## Visual Analytics Portfolio

### Revenue Concentration
![Pareto](visuals/pareto_revenue_concentration.png)

### Revenue Concentration Curve
![Lorenz](visuals/revenue_concentration_curve.png)

### CLV Distribution
![CLV Distribution](visuals/clv_distribution.png)

### Customer Value Segmentation
![Segmentation](visuals/customer_value_segmentation.png)

### Enhanced Segment Analysis
![Segments](visuals/clv_segments_ENHANCED.png)

### Customer Recency Distribution
![Recency](visuals/customer_recency_distribution.png)

### Customer Revenue Distribution
![Revenue](visuals/customer_revenue_distribution.png)

### Log Revenue Distribution
![Log Revenue](visuals/log_customer_revenue_distribution.png)

### Frequency vs Monetary Relationship
![Frequency vs Monetary](visuals/frequency_vs_monetary.png)

### Purchase Stability Check
![Stability](visuals/purchase_frequency_stability_check.png)

### Expected Profit by Segment
![Profit](visuals/expected_profit_by_segment.png)

### Recommended Budget Allocation
![Budget Allocation](visuals/recommended_budget_allocation.png)

### Enhanced Revenue Analysis
![Revenue Enhanced](visuals/revenue_ENHANCED.png)

### ROI Analysis
![ROI Analysis](visuals/roi_analysis_ENHANCED.png)

---

## Dashboard Capabilities

The Streamlit dashboard enables:

- Executive KPI monitoring  
- CAC sensitivity analysis  
- Retention ROI simulation  
- Customer segment exploration  
- Scenario-based strategic decision support  

Designed for interpretability by business stakeholders and executive decision-makers.

---

## Technical Skills Demonstrated

### Data Science & Modeling

- Probabilistic customer value modeling  
- Ensemble machine learning implementation  
- Behavioral feature engineering (RFM-based)  
- Model validation, stability checks, and performance diagnostics  

### Business Analytics

- Customer segmentation strategy development  
- ROI modeling and sensitivity analysis  
- Marketing budget optimization insights  
- Executive-level analytics communication  

### Production Thinking

- Reproducible analytics pipeline design  
- Model persistence and structured outputs  
- Interactive executive dashboards  
- Stakeholder-ready documentation  

---

## Dashboard Deployment

An interactive executive dashboard has been developed and deployed using Streamlit to demonstrate real-world decision-support capability.

The live dashboard demonstrates operationalization of predictive analytics into decision-support tooling suitable for executive and commercial environments.

### Live Demonstration Capabilities

- Executive KPI monitoring (CLV, revenue concentration, segmentation)  
- Customer acquisition cost sensitivity simulation  
- Retention ROI scenario modeling  
- Budget allocation optimization  
- Interactive customer value exploration  

### Deployment Purpose

This deployment demonstrates:

- Practical business usability beyond notebook analysis  
- Executive-facing analytics communication capability  
- Reproducible model outputs in an operational format  
- Readiness for integration into CRM or marketing analytics workflows  

### Notes

- Dashboard uses anonymized or publicly available data.  
- Financial projections are scenario-based estimates.  
- Production deployment would require operational data integration,
  security validation, governance approval, and ongoing monitoring.  

---

## Validation & Assumptions

### Analytical Validation

- Temporal holdout testing  
- Cross-validation stability checks  
- Residual diagnostics  
- Segment-level sensitivity analysis
- Overfitting risk assessment
- Feature leakage review  

### Business Assumptions

- Retention cost estimates: £3–£50 per customer  
- Conversion lift assumptions based on typical marketing benchmarks  
- 90-day ROI evaluation horizon  

These assumptions should be replaced with real operational data prior to production deployment.

---

## Use Cases

Applicable across multiple industries:

- E-commerce customer retention optimization  
- Subscription revenue forecasting  
- Loyalty program design and targeting  
- Telecommunications churn prevention  
- Financial customer profitability analysis  

---

## Limitations

- Historical transactional data only  
- External economic factors not incorporated  
- Behavioral stability assumed over prediction horizon  
- ROI projections illustrative rather than guaranteed  

---

## Disclaimer

This project is presented for demonstration purposes and reflects a structured, client-ready analytical framework. Production deployment would require integration with operational systems, validation using real financial data, and appropriate governance oversight.

This material does not constitute financial, investment, or legal advice.

---

## Author

**Medical AI & Predictive Analytics Consultant**  
Revenue Optimization | Retention Modeling | Risk-Safe Validation    

Physician (MBBS) with a Master’s in Global Communication and professional training in Machine Learning, Deep Learning, NLP, and AI for regulated environments. Experienced in interpretable risk models, decision-support systems, and capital-efficient analytics frameworks across healthcare and enterprise domains.

---


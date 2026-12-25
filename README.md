# 🌙 Zippto – Night Owl Analytics

## 🚀 Live Dashboard

Explore the interactive Zippto Night Owl Analytics dashboard:

**[Open Live Dashboard](https://zippto-night-owl-analytics-jnq6jtyzahsgd25hk4emxb.streamlit.app/)**

Built with Python, Streamlit, Pandas, and Plotly.

## 📌 Project Overview

Zippto is a data analytics project that evaluates the business performance of a 10-minute grocery delivery service operating during late-night hours (12 AM–4 AM).

The project analyzes 16 weeks of order data across Bengaluru, Gurugram, Hyderabad, and Mumbai, focusing on night delivery performance, unit economics, customer behavior, and a free-delivery experiment.

## 🎯 Business Objectives

- Compare night and day delivery performance.
- Analyze GMV, AOV, refunds, and contribution per order.
- Identify cities with unprofitable night operations.
- Measure customer repeat behavior.
- Evaluate free delivery using A/B testing.
- Build an interactive business dashboard.
- Provide data-driven business recommendations.

## 📊 Key Findings

| Metric | Result |
|---|---:|
| Night order share | 16.89% |
| Day AOV | ₹575.30 |
| Night AOV | ₹475.08 |
| Day on-time delivery | 66.58% |
| Night on-time delivery | 80.31% |
| Day contribution/order | ₹97.17 |
| Night contribution/order | -₹21.53 |
| Night customer repeat rate | 85.72% |
| Free-delivery experiment lift | +14.85% |

**Experiment insight:** Free delivery increased night orders per assigned user by 14.85%, but contribution per assigned customer was approximately 30.97% lower than the control group.

## 🛠️ Technology Stack

- Python
- Pandas and NumPy
- DuckDB and SQL
- SciPy and Statsmodels
- Streamlit
- Plotly
- Jupyter Notebook
- Git and GitHub

## 🧹 Data Processing Workflow

1. **Data Cleaning:** Removed duplicate records, excluded test orders, standardized city names, and handled timestamps.
2. **Data Preparation:** Created analysis-ready datasets for delivered orders, launch-period performance, and refunds.
3. **Business Analysis:** Calculated order metrics, revenue, delivery performance, and unit economics.
4. **Experiment Analysis:** Compared free delivery against the control group and evaluated order lift and contribution.
5. **Visualization:** Used processed datasets to power the interactive Streamlit dashboard.

## 📁 Processed Data Files

The `data/processed/` directory contains cleaned and analysis-ready datasets.

| File | Description |
|---|---|
| `cleaned_orders.csv` | Cleaned order dataset after preprocessing and quality checks. |
| `delivered_orders.csv` | Delivered order records used for completed-order analysis. |
| `launch_orders.csv` | Delivered orders used for Night Owl launch-period analysis. |
| `launch_refunds.csv` | Refund records associated with launch-period analysis. |
| `refunds.csv` | Refund records used for refund and revenue analysis. |
| `experiment_results.csv` | Results comparing control and free-delivery groups. |
| `experiment_economics.csv` | Financial comparison of experiment groups. |
| `experiment_contribution.csv` | Contribution analysis at the assigned-customer level. |
| `weekly_experiment_lift.csv` | Weekly comparison of night-order performance between experiment groups. |

## 📂 Project Structure

```text
zippto-night-owl/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
│   ├── M1_Data_Quality_Report.md
│   ├── M2_Unit_Economics_Report.md
│   ├── M3_Business_Questions_and_Answers.md
│   ├── M4_Experiment_Analysis.md
│   ├── M5_Dashboard_Report.md
│   ├── M6_CFO_Memo.md
│   ├── M7_AI_Usage_and_Verification_Report.md
│   ├── PROJECT_WALKTHROUGH.md
│   └── Zippto_Night_Owl_Consolidated_Report_M1-M7.pdf
├── sql/
│   └── m3_business_queries.sql
├── requirements.txt
└── README.md
```

## 📈 Dashboard Features

- City filter
- Day/night hour-band filter
- Week filter
- Experiment-group filter
- Business performance KPIs
- City-wise GMV and order analysis
- AOV and on-time delivery comparisons
- Weekly experiment lift analysis
- Experiment economics
- Filtered order-level details

## 📑 Reports and Deliverables

The project includes seven analytical deliverables:

- [M1 – Data Quality Report](reports/M1_Data_Quality_Report.md)
- [M2 – Unit Economics Report](reports/M2_Unit_Economics_Report.md)
- [M3 – Business Questions and Answers](reports/M3_Business_Questions_and_Answers.md)
- [M4 – Experiment Analysis](reports/M4_Experiment_Analysis.md)
- [M5 – Dashboard Report](reports/M5_Dashboard_Report.md)
- [M6 – CFO Memo](reports/M6_CFO_Memo.md)
- [M7 – AI Usage and Verification Report](reports/M7_AI_Usage_and_Verification_Report.md)
- [Project Walkthrough](reports/PROJECT_WALKTHROUGH.md)
- [Download Consolidated M1–M7 Report (PDF)](reports/Zippto_Night_Owl_Consolidated_Report_M1-M7.pdf)

## 💡 Business Recommendation

Night operations have negative contribution per order despite better on-time delivery performance.

Free delivery increases night orders per assigned user but reduces contribution per assigned customer.

A targeted night-growth strategy with minimum basket values, improved order density, and city-level cost optimization is preferable to a universal free-delivery rollout.

## 💻 Run the Dashboard Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/charankumarkonchada/zippto-night-owl-analytics.git
   cd zippto-night-owl-analytics
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the dashboard:

   ```bash
   streamlit run dashboard/app.py
   ```

---

**Project:** Zippto – Night Owl Analytics
**Analysis period:** 3 August – 22 November 2026
**Launch analysis period:** 28 September – 22 November 2026
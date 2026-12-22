
# M5 – Interactive Business Dashboard

## 1. Objective
To build an interactive dashboard for analyzing Zippto's night and day
grocery delivery performance across four cities.

## 2. Technology Used
- Python
- Streamlit
- Pandas
- Plotly

## 3. Dashboard Location
`dashboard/app.py`

## 4. Key Performance Indicators
- Total delivered orders
- Gross GMV
- Night order share
- Overall on-time delivery percentage
- Day average order value
- Night average order value
- Day on-time delivery percentage
- Night on-time delivery percentage

## 5. Dashboard Filters
- City: Bengaluru, Gurugram, Hyderabad, Mumbai
- Hour Band: Night and Day
- Week: Weekly date ranges
- Experiment Group: Control and Free Delivery

## 6. Visualizations
- GMV by city
- Orders by city
- Day versus Night AOV
- Day versus Night on-time delivery
- Hourly order distribution
- Weekly experiment lift
- Experiment economics and contribution analysis
- Filtered order-level details

## 7. Main Dashboard Findings
- Total delivered orders since launch: 173,726
- Gross GMV: ₹97,003,805
- Night order share: 16.89%
- Day AOV: ₹575.30
- Night AOV: ₹475.08
- Day on-time delivery: 66.58%
- Night on-time delivery: 80.31%

## 8. Validation
The dashboard was tested using the available dataset.
City, hour-band, week, and experiment-group filters were checked.
The dashboard successfully updates its displayed results when filters change.

## 9. Conclusion
The dashboard provides an interactive view of business performance,
unit economics, delivery operations, and the free-delivery experiment.
It helps stakeholders compare night and day operations and identify
areas requiring business attention.


from pathlib import Path

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# LOAD DATA

@st.cache_data
def load_data():

    orders = pd.read_csv(DATA_DIR / "launch_orders.csv")
    refunds = pd.read_csv(DATA_DIR / "launch_refunds.csv")
    experiment = pd.read_csv(
        DATA_DIR / "experiment_results.csv"
    )
    weekly = pd.read_csv(
    DATA_DIR / "weekly_experiment_lift.csv",
    index_col=0
    )

    weekly.index.name = "week"
    weekly = weekly.reset_index()
    economics = pd.read_csv(
            DATA_DIR / "experiment_economics.csv"
    )
    contribution = pd.read_csv(
        DATA_DIR / "experiment_contribution.csv"
    )

    orders["created_at"] = pd.to_datetime(
    orders["created_at"],
    utc=True
    ).dt.tz_convert("Asia/Kolkata")

    orders["order_date"] = pd.to_datetime(
        orders["order_date"]
    )

    return (
        orders,
        refunds,
        experiment,
        weekly,
        economics,
        contribution
    )


orders, refunds, experiment, weekly, economics, contribution = (
    load_data()
)

# TITLE

st.title("🌙 Zippto – Night Owl Analytics")

st.caption(
    "Night delivery performance | Launch analysis | "
    "28 September – 22 November 2026"
)

# SIDEBAR FILTERS

st.sidebar.header("Dashboard Filters")

cities = sorted(orders["city"].unique())

selected_cities = st.sidebar.multiselect(
    "Select City",
    cities,
    default=cities
)

hour_options = ["Night", "Day"]

selected_hours = st.sidebar.multiselect(
    "Select Hour Band",
    hour_options,
    default=hour_options
)

weeks = sorted(orders["order_week"].dropna().unique())

selected_weeks = st.sidebar.multiselect(
    "Select Week",
    weeks,
    default=weeks
)

# EXPERIMENT GROUP FILTER

experiment_groups = sorted(
    experiment["experiment_group"].unique()
)

selected_experiment_groups = st.sidebar.multiselect(
    "Select Experiment Group",
    experiment_groups,
    default=experiment_groups
)

# FILTER ORDERS

# FILTER ORDERS

selected_customers = experiment.loc[
    experiment["experiment_group"].isin(
        selected_experiment_groups
    ),
    "customer_id"
]

filtered_orders = orders[
    (orders["city"].isin(selected_cities))
    & (orders["hour_band"].isin(selected_hours))
    & (orders["order_week"].isin(selected_weeks))
    & (orders["customer_id"].isin(selected_customers))
].copy()

if filtered_orders.empty:
    st.warning("No orders match the selected filters.")
    st.stop()

# KPI CALCULATIONS

total_orders = len(filtered_orders)

total_gmv = filtered_orders["gmv"].sum()

night_orders = filtered_orders[
    filtered_orders["hour_band"] == "Night"
]

night_share = (
    len(night_orders) / total_orders * 100
)

aov = filtered_orders["gmv"].mean()

on_time_rate = (
    filtered_orders["on_time"].astype(bool).mean() * 100
)

# KPI CARDS

st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Delivered Orders",
    f"{total_orders:,}"
)

c2.metric(
    "Gross GMV",
    f"₹{total_gmv:,.0f}"
)

c3.metric(
    "Night Order Share",
    f"{night_share:.2f}%"
)

c4.metric(
    "On-Time Delivery",
    f"{on_time_rate:.2f}%"
)

# CITY PERFORMANCE

st.subheader("City Performance")

city_summary = (
    filtered_orders.groupby("city")
    .agg(
        orders=("order_id", "count"),
        gmv=("gmv", "sum"),
        average_order_value=("gmv", "mean")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:

    fig = px.bar(
        city_summary,
        x="city",
        y="gmv",
        color="city",
        title="Gross GMV by City",
        labels={
            "city": "City",
            "gmv": "GMV (₹)"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.bar(
        city_summary,
        x="city",
        y="orders",
        color="city",
        title="Delivered Orders by City"
    )

    st.plotly_chart(fig, use_container_width=True)

# NIGHT VS DAY PERFORMANCE

st.subheader("Night vs Day Performance")

hour_summary = (
    filtered_orders.groupby("hour_band")
    .agg(
        orders=("order_id", "count"),
        aov=("gmv", "mean"),
        on_time_rate=("on_time", "mean")
    )
    .reset_index()
)

hour_summary["on_time_rate"] *= 100

col1, col2 = st.columns(2)

with col1:

    fig = px.bar(
        hour_summary,
        x="hour_band",
        y="aov",
        color="hour_band",
        title="Average Order Value"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.bar(
        hour_summary,
        x="hour_band",
        y="on_time_rate",
        color="hour_band",
        title="On-Time Delivery Rate (%)"
    )

    st.plotly_chart(fig, use_container_width=True)

# BUSINESS INSIGHTS

st.subheader("Business Insights")

day_data = hour_summary[
    hour_summary["hour_band"] == "Day"
]

night_data = hour_summary[
    hour_summary["hour_band"] == "Night"
]

if not day_data.empty and not night_data.empty:

    day_aov = day_data["aov"].iloc[0]
    night_aov = night_data["aov"].iloc[0]

    day_ontime = day_data["on_time_rate"].iloc[0]
    night_ontime = night_data["on_time_rate"].iloc[0]

    st.info(
        f"""
        **Night vs Day Comparison**

        - Night AOV: ₹{night_aov:.2f}
        - Day AOV: ₹{day_aov:.2f}
        - Night on-time delivery: {night_ontime:.2f}%
        - Day on-time delivery: {day_ontime:.2f}%
        """
    )

# HOURLY ORDER DISTRIBUTION

st.subheader("Orders by Hour")

hourly = (
    filtered_orders.groupby("hour")
    .size()
    .reset_index(name="orders")
)

fig = px.line(
    hourly,
    x="hour",
    y="orders",
    markers=True,
    title="Order Distribution Across 24 Hours"
)

st.plotly_chart(fig, use_container_width=True)

# EXPERIMENT ANALYSIS

st.subheader("Free Delivery Experiment")

filtered_experiment = experiment[
    experiment["experiment_group"].isin(
        selected_experiment_groups
    )
].copy()

experiment_group = (
    filtered_experiment.groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        night_orders=("night_orders", "sum"),
        avg_orders_per_user=("night_orders", "mean")
    )
    .reset_index()
)

fig = px.bar(
    experiment_group,
    x="experiment_group",
    y="avg_orders_per_user",
    color="experiment_group",
    title="Night Orders per Assigned Customer"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    experiment_group,
    use_container_width=True,
    hide_index=True
)

# WEEKLY EXPERIMENT LIFT

st.subheader("Weekly Free Delivery Impact")

# Ensure week is a normal column
weekly_chart = weekly.copy()

# Remove any accidental duplicate column names
weekly_chart = weekly_chart.loc[
    :, ~weekly_chart.columns.duplicated()
]

# Convert lift values to numeric
weekly_chart["lift_percent"] = pd.to_numeric(
    weekly_chart["lift_percent"],
    errors="coerce"
)

weekly_chart = weekly_chart.dropna(
    subset=["lift_percent"]
)

fig = px.line(
    weekly_chart,
    x="week",
    y="lift_percent",
    markers=True,
    title="Weekly Lift in Night Orders (%)"
)

fig.add_hline(
    y=0,
    line_dash="dash",
    annotation_text="No lift"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# EXPERIMENT ECONOMICS

st.subheader("Experiment Unit Economics")

filtered_economics = economics[
    economics["experiment_group"].isin(
        selected_experiment_groups
    )
]

filtered_contribution = contribution[
    contribution["experiment_group"].isin(
        selected_experiment_groups
    )
]

st.write("Experiment Order Economics")

st.dataframe(
    filtered_economics,
    use_container_width=True,
    hide_index=True
)

st.write("Contribution per Assigned Customer")

st.dataframe(
    filtered_contribution,
    use_container_width=True,
    hide_index=True
)

# FINAL DATA TABLE

# FINAL DATA TABLE

st.subheader("Filtered Order Details")

display_columns = [
    "order_id",
    "customer_id",
    "city",
    "created_at",
    "hour_band",
    "gmv",
    "discount",
    "delivery_fee",
    "delivered_minutes",
    "promised_minutes",
    "on_time"
]

st.dataframe(
    filtered_orders[display_columns],
    use_container_width=True,
    hide_index=True
)
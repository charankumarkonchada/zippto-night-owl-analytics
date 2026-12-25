# Zippto Night Owl Analytics – Project Walkthrough

## 1. Project Overview

This project analyzes Zippto's Night Owl grocery delivery service to understand customer behavior, delivery performance, profitability, and the impact of free delivery.

Night Owl operations are defined as midnight to 4:00 AM IST.

## 2. Project Objectives

- Analyze night-time and daytime order performance.
- Compare performance across four cities.
- Understand customer ordering and repeat behavior.
- Evaluate delivery speed and refund rates.
- Measure the impact of a free delivery experiment.
- Provide business recommendations based on data.

## 3. Technologies Used

- Python
- Pandas and NumPy
- DuckDB SQL
- Streamlit
- Git and GitHub

## 4. Data Cleaning

I used Python with Pandas and NumPy to prepare the raw order data.

The cleaning process included:

- Identifying and removing duplicate records.
- Handling missing values.
- Removing test orders.
- Standardizing city names.
- Converting timestamps into a consistent format.
- Creating time-based fields for analysis.

## 5. Data Analysis

I used DuckDB SQL and Python to analyze:

- Total orders and gross merchandise value (GMV).
- Average order value (AOV).
- Night versus daytime performance.
- City-wise performance.
- Delivery performance.
- Customer repeat rates.
- Refund rates.
- Contribution per order.

## 6. Free Delivery Experiment

I compared a control group with a free delivery treatment group.

The analysis measured:

- Orders per assigned user.
- Customer conversion.
- Contribution per assigned customer.
- Percentage lift.
- Statistical significance.

The experiment showed increased ordering activity, but lower contribution per assigned customer.

## 7. Key Findings

- Night orders represented approximately 16.89% of orders.
- Night AOV was lower than daytime AOV.
- Night on-time delivery performance was higher than daytime performance.
- Night refund rates were higher than daytime refund rates.
- Night contribution per order was negative.
- The free delivery experiment increased order frequency but reduced contribution per assigned customer.

## 8. Business Recommendations

- Continue Night Owl as a controlled pilot.
- Avoid offering free delivery universally.
- Improve rider utilization and order density.
- Optimize operations in lower-performing cities.
- Test minimum basket-value thresholds.
- Monitor contribution per order before expanding.

## 9. Final Outcome

The project demonstrates an end-to-end data analytics workflow, from data cleaning and SQL analysis to experimentation, business recommendations, and dashboard development.

The objective is to turn raw operational data into actionable business insights.

# M3 – Business Questions and SQL Analysis
## Zippto Night Owl Analytics

### 1. Objective

This analysis answers 12 business questions using cleaned order, refund, customer and experiment datasets.

The analysis focuses on delivery performance, revenue, profitability, customer retention, data quality and free-delivery experiment performance.

### 2. Business Questions and Results

| No. | Business Question | Result |
|---|---|---|
| 1 | How many delivered orders remain after cleaning? | 316,981 |
| 2 | Which city has the highest net GMV since launch? | Bengaluru – ₹32,123,771.74 |
| 3 | What percentage of orders since launch occur at night? | 16.89% |
| 4 | What is the night vs day AOV? | Night ₹475.08; Day ₹575.30 |
| 5 | What is the night vs day on-time delivery percentage? | Night 80.31%; Day 66.58% |
| 6 | What is the night vs day contribution margin per order? | Night -₹21.53; Day ₹97.17 |
| 7 | Which city has the most negative night contribution margin per order? | Hyderabad – -₹52.14 |
| 8 | What percentage of night customers place at least two night orders? | 85.72% |
| 9 | What is the night vs day refund rate? | Night 2.72%; Day 1.81% |
| 10 | How many duplicate order rows were removed? | 3,702 |
| 11 | How many raw records contained UTC timestamps? | 102,224 |
| 12 | What is the free-delivery experiment's lift in night orders per assigned user? | +14.85% |

### 3. Key Business Insights

**Revenue:** Bengaluru generated the highest net GMV since launch, followed by Mumbai, Gurugram and Hyderabad.

**Delivery performance:** Night deliveries achieved an 80.31% on-time rate, compared with 66.58% during the day.

**Customer behaviour:** The night repeat customer rate was 85.72%, indicating strong repeat usage among customers who placed night orders.

**Profitability:** Night delivery generated negative contribution margin per order, while day delivery remained profitable.

**Refunds:** Night refund rate was higher than day refund rate.

**Experiment:** Free delivery increased night orders per assigned user by 14.85%, but the increase in night conversion was not statistically significant. Contribution per assigned user was lower in the free-delivery group.

### 4. Conclusion

The analysis indicates that Zippto's night delivery service has strong repeat usage and better on-time performance, but its current contribution economics are negative.

Free delivery increased order frequency, but the lower contribution per assigned customer suggests that a universal free-delivery rollout may not be financially attractive.

Targeted promotions and city-level cost optimization should be evaluated before expanding the service.
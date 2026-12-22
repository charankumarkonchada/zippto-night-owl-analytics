
-- ZIPPT0 NIGHT OWL PROJECT
-- M3: Business Questions and SQL Analysis
-- Database: DuckDB

-- Q1. Total delivered orders after cleaning
SELECT COUNT(*) AS total_delivered_orders
FROM delivered_orders;


-- Q2. Net GMV by city since launch
WITH city_gmv AS (
    SELECT city, SUM(gmv) AS gross_gmv
    FROM launch_orders
    GROUP BY city
),
city_refunds AS (
    SELECT o.city, SUM(ABS(r.gmv)) AS refunded_gmv
    FROM refunds r
    JOIN launch_orders o
      ON o.order_id = REGEXP_REPLACE(r.order_id, '-R$', '')
    WHERE r.created_at >= TIMESTAMP '2026-09-28 00:00:00'
    GROUP BY o.city
)
SELECT
    g.city,
    ROUND(g.gross_gmv, 2) AS gross_gmv,
    ROUND(COALESCE(r.refunded_gmv, 0), 2) AS refunded_gmv,
    ROUND(g.gross_gmv - COALESCE(r.refunded_gmv, 0), 2) AS net_gmv
FROM city_gmv g
LEFT JOIN city_refunds r ON g.city = r.city
ORDER BY net_gmv DESC;


-- Q3. Night share of orders since launch
SELECT
    COUNT(*) AS total_orders,
    SUM(CASE WHEN hour_band = 'Night' THEN 1 ELSE 0 END) AS night_orders,
    ROUND(
        100.0 * SUM(CASE WHEN hour_band = 'Night' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS night_order_share_percent
FROM launch_orders;


-- Q4. Average order value by hour band
SELECT
    hour_band,
    COUNT(*) AS total_orders,
    ROUND(SUM(gmv), 2) AS total_gmv,
    ROUND(AVG(gmv), 2) AS average_order_value
FROM launch_orders
GROUP BY hour_band
ORDER BY hour_band;


-- Q5. On-time delivery percentage by hour band
SELECT
    hour_band,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN delivered_minutes <= promised_minutes THEN 1 ELSE 0 END)
        AS on_time_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivered_minutes <= promised_minutes THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS on_time_percentage
FROM launch_orders
GROUP BY hour_band
ORDER BY hour_band;


-- Q6. Contribution margin per order by hour band
-- Includes rider, packaging, and allocated night store costs.
WITH calendar AS (
    SELECT CAST(d AS DATE) AS order_date
    FROM generate_series(
        DATE '2026-09-28',
        DATE '2026-11-22',
        INTERVAL 1 DAY
    ) AS t(d)
),
store_nights AS (
    SELECT s.store_id, c.order_date
    FROM stores s
    CROSS JOIN calendar c
    WHERE s.night_enabled = TRUE
),
night_order_counts AS (
    SELECT store_id, CAST(created_at AS DATE) AS order_date,
           COUNT(*) AS night_orders
    FROM launch_orders
    WHERE hour_band = 'Night'
    GROUP BY store_id, CAST(created_at AS DATE)
),
store_night_costs AS (
    SELECT
        sn.store_id,
        sn.order_date,
        COALESCE(noc.night_orders, 0) AS night_orders
    FROM store_nights sn
    LEFT JOIN night_order_counts noc
      ON sn.store_id = noc.store_id
     AND sn.order_date = noc.order_date
),
order_economics AS (
    SELECT
        o.hour_band,
        o.gmv,
        o.discount,
        o.delivery_fee,
        rc.rider_cost_per_order,
        CASE WHEN o.hour_band = 'Night' THEN
            COALESCE(2300.0 / NULLIF(snc.night_orders, 0), 0)
        ELSE 0 END AS allocated_store_cost,
        0.22 * (o.gmv - o.discount) + o.delivery_fee
          - rc.rider_cost_per_order - 7.0
          - CASE WHEN o.hour_band = 'Night' THEN
              COALESCE(2300.0 / NULLIF(snc.night_orders, 0), 0)
            ELSE 0 END AS contribution
    FROM launch_orders o
    JOIN rider_costs rc ON o.hour = rc.hour
    LEFT JOIN store_night_costs snc
      ON o.store_id = snc.store_id
     AND CAST(o.created_at AS DATE) = snc.order_date
)
SELECT
    hour_band,
    COUNT(*) AS total_orders,
    ROUND(SUM(contribution), 2) AS total_contribution,
    ROUND(AVG(contribution), 2) AS contribution_per_order
FROM order_economics
GROUP BY hour_band
ORDER BY hour_band;


-- Q7. City with the most negative night contribution margin per order
WITH night_order_counts AS (
    SELECT store_id, CAST(created_at AS DATE) AS order_date,
           COUNT(*) AS night_orders
    FROM launch_orders
    WHERE hour_band = 'Night'
    GROUP BY store_id, CAST(created_at AS DATE)
),
night_economics AS (
    SELECT
        o.city,
        o.gmv,
        o.discount,
        o.delivery_fee,
        rc.rider_cost_per_order,
        COALESCE(2300.0 / NULLIF(noc.night_orders, 0), 0) AS store_cost,
        0.22 * (o.gmv - o.discount) + o.delivery_fee
          - rc.rider_cost_per_order - 7.0
          - COALESCE(2300.0 / NULLIF(noc.night_orders, 0), 0)
          AS contribution
    FROM launch_orders o
    JOIN rider_costs rc ON o.hour = rc.hour
    JOIN stores s ON o.store_id = s.store_id
    LEFT JOIN night_order_counts noc
      ON o.store_id = noc.store_id
     AND CAST(o.created_at AS DATE) = noc.order_date
    WHERE o.hour_band = 'Night'
      AND s.night_enabled = TRUE
)
SELECT
    city,
    COUNT(*) AS night_orders,
    ROUND(SUM(contribution), 2) AS total_contribution,
    ROUND(AVG(contribution), 2) AS contribution_per_order
FROM night_economics
GROUP BY city
ORDER BY contribution_per_order ASC;


-- Q8. Night customer repeat rate
WITH customer_night_orders AS (
    SELECT customer_id, COUNT(*) AS night_orders
    FROM launch_orders
    WHERE hour_band = 'Night'
    GROUP BY customer_id
)
SELECT
    COUNT(*) AS night_customers,
    SUM(CASE WHEN night_orders >= 2 THEN 1 ELSE 0 END)
        AS repeat_night_customers,
    ROUND(
        100.0 * SUM(CASE WHEN night_orders >= 2 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS night_repeat_rate_percent
FROM customer_night_orders;


-- Q9. Refund rate by original order hour band
WITH order_refunds AS (
    SELECT
        REGEXP_REPLACE(order_id, '-R$', '') AS original_order_id,
        SUM(ABS(gmv)) AS refunded_gmv
    FROM refunds
    WHERE created_at >= TIMESTAMP '2026-09-28 00:00:00'
    GROUP BY REGEXP_REPLACE(order_id, '-R$', '')
)
SELECT
    o.hour_band,
    ROUND(SUM(o.gmv), 2) AS gross_gmv,
    ROUND(SUM(COALESCE(r.refunded_gmv, 0)), 2) AS refunded_gmv,
    ROUND(
        100.0 * SUM(COALESCE(r.refunded_gmv, 0)) / SUM(o.gmv), 2
    ) AS refund_rate_percent
FROM launch_orders o
LEFT JOIN order_refunds r ON o.order_id = r.original_order_id
GROUP BY o.hour_band
ORDER BY o.hour_band;


-- Q10. Duplicate order rows in raw data
SELECT
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_rows_removed
FROM read_csv_auto('data/raw/orders.csv');


-- Q11. Raw records containing UTC timestamps
SELECT COUNT(*) AS utc_timestamp_rows
FROM read_csv_auto('data/raw/orders.csv')
WHERE source_system = 'legacy_pos';


-- Q12. Free delivery experiment: night orders per assigned user
SELECT
    experiment_group,
    COUNT(DISTINCT customer_id) AS assigned_users,
    SUM(night_orders) AS total_night_orders,
    ROUND(AVG(night_orders), 4) AS avg_night_orders_per_user,
    ROUND(
        100.0 * COUNT(CASE WHEN night_orders > 0 THEN 1 END)
        / COUNT(DISTINCT customer_id), 2
    ) AS night_conversion_percent
FROM experiment_results
GROUP BY experiment_group
ORDER BY experiment_group;

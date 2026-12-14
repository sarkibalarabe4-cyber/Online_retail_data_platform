{{ config(materialized='table') }}

WITH customer_spending AS (
    SELECT
        customer_id,
        SUM(total_amount) AS lifetime_value,
        COUNT(order_id) AS total_orders
    FROM {{ ref('int_orders') }}
    WHERE status NOT IN ('cancelled', 'refunded')
    GROUP BY customer_id
)

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    COALESCE(s.lifetime_value, 0) AS lifetime_value,
    COALESCE(s.total_orders, 0) AS total_orders,
    CASE
        WHEN COALESCE(s.lifetime_value, 0) >= 500000 THEN 'Gold'
        WHEN COALESCE(s.lifetime_value, 0) >= 100000 THEN 'Silver'
        ELSE 'Bronze'
    END AS customer_tier
FROM {{ ref('dim_customers') }} c
LEFT JOIN customer_spending s
    ON c.customer_id = s.customer_id

WITH first_purchase AS (
    SELECT
        customer_id,
        MIN(DATE_TRUNC('month', order_date)) AS first_order_month
    FROM {{ ref('int_orders') }}
    WHERE status NOT IN ('cancelled', 'refunded')
    GROUP BY customer_id
),

monthly_customers AS (
    SELECT DISTINCT
        customer_id,
        DATE_TRUNC('month', order_date) AS order_month
    FROM {{ ref('int_orders') }}
    WHERE status NOT IN ('cancelled', 'refunded')
)

SELECT
    m.order_month,
    COUNT(DISTINCT CASE
        WHEN m.order_month = f.first_order_month
        THEN m.customer_id
    END) AS new_customers,
    COUNT(DISTINCT CASE
        WHEN m.order_month > f.first_order_month
        THEN m.customer_id
    END) AS returning_customers
FROM monthly_customers m
JOIN first_purchase f
    ON m.customer_id = f.customer_id
GROUP BY m.order_month
ORDER BY m.order_month;

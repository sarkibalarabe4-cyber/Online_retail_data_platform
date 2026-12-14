WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', order_date) AS month,
        SUM(total_amount) AS revenue
    FROM {{ ref('int_orders') }}
    WHERE status NOT IN ('cancelled', 'refunded')
    GROUP BY DATE_TRUNC('month', order_date)
)

SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue,
    revenue - LAG(revenue) OVER (ORDER BY month) AS revenue_difference
FROM monthly_revenue
ORDER BY month;

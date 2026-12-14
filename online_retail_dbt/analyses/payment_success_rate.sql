SELECT
    payment_method,
    COUNT(*) AS total_transactions,
    SUM(
        CASE
            WHEN LOWER(payment_status) = 'success' THEN 1
            ELSE 0
        END
    ) AS successful_transactions,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN LOWER(payment_status) = 'success' THEN 1
                ELSE 0
            END
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS success_rate_percentage
FROM {{ ref('stg_payments') }}
GROUP BY payment_method
ORDER BY success_rate_percentage DESC;

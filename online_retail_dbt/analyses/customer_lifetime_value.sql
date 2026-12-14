SELECT
    customer_id,
    first_name,
    last_name,
    lifetime_value,
    total_orders,
    customer_tier
FROM {{ ref('customer_lifetime_value') }}
ORDER BY lifetime_value DESC;

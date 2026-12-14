{{ config(materialized='table', schema='marts') }}

SELECT
    o.order_id,
    o.customer_id,
    o.shipping_address_id,
    o.order_date,
    o.status,
    o.total_amount,
    COUNT(oi.order_item_id) AS total_items,
    SUM(oi.quantity) AS total_quantity,
    SUM(oi.quantity * oi.unit_price) AS gross_sales,
    SUM(oi.quantity * oi.unit_price * oi.discount_pct / 100) AS total_discount
FROM {{ ref('stg_orders') }} o
LEFT JOIN {{ ref('stg_order_items') }} oi
    ON o.order_id = oi.order_id
GROUP BY
    o.order_id,
    o.customer_id,
    o.shipping_address_id,
    o.order_date,
    o.status,
    o.total_amount

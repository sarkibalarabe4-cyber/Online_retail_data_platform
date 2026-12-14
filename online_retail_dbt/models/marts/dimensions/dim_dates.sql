{{ config(materialized='table', schema='marts') }}

SELECT DISTINCT
    CAST(order_date AS DATE) AS date_day,
    EXTRACT(YEAR FROM order_date) AS year,
    EXTRACT(MONTH FROM order_date) AS month,
    EXTRACT(DAY FROM order_date) AS day,
    TO_CHAR(order_date, 'Month') AS month_name,
    EXTRACT(QUARTER FROM order_date) AS quarter
FROM {{ ref('stg_orders') }}
WHERE order_date IS NOT NULL

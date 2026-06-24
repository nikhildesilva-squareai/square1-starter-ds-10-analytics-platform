-- Mart: order fact. GRAIN = one row per order line. This is where revenue is
-- defined: revenue = quantity * price (the price comes from the product dim).
-- TODO:
--   - start from {{ ref('stg_orders') }}
--   - join {{ ref('stg_products') }} on product_id to get price
--   - (optionally join {{ ref('stg_customers') }} to denormalise segment/region)
--   - compute revenue = quantity * price
--   - keep: order_id (PK), customer_id, product_id, order_date, quantity, revenue
--
-- Stretch: make this an incremental model so re-runs only process new orders:
--   {{ config(materialized='incremental', unique_key='order_id') }}
with orders as (
    select * from {{ ref('stg_orders') }}
),
products as (
    select * from {{ ref('stg_products') }}
)
select
    -- TODO: o.order_id, o.customer_id, o.product_id, o.order_date, o.quantity,
    --       o.quantity * p.price as revenue
    *
from orders o
-- TODO: left join products p on o.product_id = p.product_id

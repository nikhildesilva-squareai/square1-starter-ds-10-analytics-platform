-- Staging: orders. Thin and one-to-one with raw — but this is where you clean the
-- dirt: ~1.5% of rows have a blank `quantity`.
-- TODO:
--   - select from {{ source('raw', 'raw_orders') }}
--   - cast order_date to date, quantity to integer
--   - decide how to handle the missing quantity (drop the row, or coalesce to a
--     sensible default) and document the choice
--   - keep: order_id, customer_id, product_id, order_date, quantity
with source as (
    select * from {{ source('raw', 'raw_orders') }}
)
select
    -- TODO: order_id, customer_id, product_id, order_date::date as order_date,
    --       <cleaned quantity>::int as quantity
    *
from source

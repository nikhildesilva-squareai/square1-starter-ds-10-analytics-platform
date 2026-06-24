-- Mart: revenue rolled up by customer segment and order month. This is the
-- aggregate the dashboard's trend + segment breakdown read from.
-- GRAIN = one row per (segment, order_month).
-- TODO:
--   - start from {{ ref('fct_orders') }}
--   - join {{ ref('dim_customer') }} to get segment
--   - bucket order_date to month (e.g. date_trunc('month', order_date))
--   - sum(revenue) grouped by segment, order_month
with f as (
    select * from {{ ref('fct_orders') }}
),
c as (
    select * from {{ ref('dim_customer') }}
)
select
    -- TODO: c.segment,
    --       date_trunc('month', f.order_date) as order_month,
    --       sum(f.revenue) as revenue
    *
from f
-- TODO: join c on f.customer_id = c.customer_id
-- TODO: group by 1, 2

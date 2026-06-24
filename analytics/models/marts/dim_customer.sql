-- Mart: customer dimension. One row per customer, sourced from staging.
-- TODO:
--   - select from {{ ref('stg_customers') }}
--   - expose: customer_id (PK), segment, region, signup_date
--   - (optional) derive signup_month / tenure for convenience
select
    -- TODO: customer_id, segment, region, signup_date
    *
from {{ ref('stg_customers') }}

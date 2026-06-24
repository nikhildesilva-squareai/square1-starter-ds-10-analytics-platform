-- Mart: product dimension. One row per product, sourced from staging.
-- TODO:
--   - select from {{ ref('stg_products') }}
--   - expose: product_id (PK), category, price
select
    -- TODO: product_id, category, price
    *
from {{ ref('stg_products') }}

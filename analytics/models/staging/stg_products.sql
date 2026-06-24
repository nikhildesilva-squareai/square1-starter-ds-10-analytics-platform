-- Staging: products. Thin and one-to-one with raw.
-- TODO:
--   - select from {{ source('raw', 'raw_products') }}
--   - cast price to numeric
--   - keep: product_id, category, price
with source as (
    select * from {{ source('raw', 'raw_products') }}
)
select
    -- TODO: product_id, category, price::numeric as price
    *
from source

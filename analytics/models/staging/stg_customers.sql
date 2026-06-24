-- Staging: customers. Thin and one-to-one with raw — rename/cast only, no joins,
-- no business logic.
-- TODO:
--   - select from {{ source('raw', 'raw_customers') }}
--   - cast signup_date to date
--   - keep: customer_id, segment, signup_date, region
with source as (
    select * from {{ source('raw', 'raw_customers') }}
)
select
    -- TODO: customer_id, segment, signup_date::date as signup_date, region
    *
from source

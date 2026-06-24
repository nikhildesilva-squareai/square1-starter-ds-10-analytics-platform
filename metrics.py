"""
Pure-Python metric helpers — the same maths your dbt marts and Streamlit KPIs
rely on, kept testable without a warehouse. Each takes an *orders* DataFrame that
already carries `revenue` (= quantity * price), a `segment`, and an `order_date`.
Tests define the contract; vectorise with pandas (no per-row Python loops).
"""
from __future__ import annotations
import pandas as pd


def revenue_by_segment(orders: pd.DataFrame) -> pd.DataFrame:
    """Total revenue per customer segment.

    TODO: group `orders` by `segment` and sum `revenue`.
    Return a DataFrame with columns ['segment', 'revenue'], one row per segment,
    sorted by revenue descending.
    """
    raise NotImplementedError("Implement revenue_by_segment")


def monthly_revenue(orders: pd.DataFrame) -> pd.DataFrame:
    """Total revenue per calendar month (the trend-chart series).

    TODO: bucket `order_date` to month ('YYYY-MM') and sum `revenue`.
    Return a DataFrame with columns ['month', 'revenue'] sorted by month ascending.
    """
    raise NotImplementedError("Implement monthly_revenue")

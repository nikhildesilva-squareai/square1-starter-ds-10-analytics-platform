"""Contract tests — fail against the starter stubs; make them pass."""
import pandas as pd
from metrics import revenue_by_segment, monthly_revenue


def _orders() -> pd.DataFrame:
    # Tiny order-line frame: revenue already computed (= quantity * price).
    return pd.DataFrame({
        "order_id": ["O1", "O2", "O3", "O4"],
        "segment": ["enterprise", "smb", "enterprise", "smb"],
        "order_date": pd.to_datetime(
            ["2024-01-10", "2024-01-22", "2024-02-05", "2024-02-18"]
        ),
        "revenue": [100.0, 30.0, 50.0, 20.0],
    })


def test_revenue_by_segment_sums_and_sorts():
    out = revenue_by_segment(_orders())
    assert list(out.columns) == ["segment", "revenue"]
    # enterprise = 100 + 50 = 150 (top), smb = 30 + 20 = 50
    assert out.iloc[0]["segment"] == "enterprise"
    assert out.iloc[0]["revenue"] == 150.0
    assert out.set_index("segment").loc["smb", "revenue"] == 50.0


def test_monthly_revenue_buckets_by_month():
    out = monthly_revenue(_orders())
    assert list(out.columns) == ["month", "revenue"]
    by_month = dict(zip(out["month"].astype(str), out["revenue"]))
    assert by_month["2024-01"] == 130.0   # 100 + 30
    assert by_month["2024-02"] == 70.0    # 50 + 20


def test_monthly_revenue_is_sorted_ascending():
    out = monthly_revenue(_orders())
    months = out["month"].astype(str).tolist()
    assert months == sorted(months)

"""
Streamlit dashboard — the trusted view of the business.

Reads the dbt marts (fct_orders joined to its dims, or a pre-joined mart) and
shows headline KPIs, filters, and a revenue trend. Every number here must
reconcile to the marts — no recomputing business logic in the UI.

Run:  streamlit run app.py
"""
import pandas as pd
import streamlit as st

# TODO: load the marts. In dev you can read fct_orders + dims from your warehouse
#       (e.g. a DuckDB file or a Postgres connection), or export the joined mart
#       to data/. The frame should have: order_date, segment, category, revenue.
# from metrics import revenue_by_segment, monthly_revenue


def load_orders() -> pd.DataFrame:
    """Return the order-line mart with columns:
    order_id, order_date, segment, category, revenue.
    TODO: query your warehouse (fct_orders + dim_customer + dim_product)."""
    raise NotImplementedError("Load fct_orders joined to its dimensions")


def main() -> None:
    st.set_page_config(page_title="Analytics Platform", layout="wide")
    st.title("Full Analytics Platform")

    orders = load_orders()

    # TODO: filters — segment, category, date range (st.sidebar / st.multiselect / st.date_input)
    # TODO: apply the filters to `orders`

    # TODO: KPIs in st.columns — total revenue, order count, average order value
    # col1, col2, col3 = st.columns(3)
    # col1.metric("Revenue", f"${orders['revenue'].sum():,.0f}")

    # TODO: revenue trend chart — monthly_revenue(orders) -> st.line_chart
    # TODO: revenue by segment — revenue_by_segment(orders) -> st.bar_chart

    st.info("TODO: build the KPIs, filters, and trend chart.")


if __name__ == "__main__":
    main()

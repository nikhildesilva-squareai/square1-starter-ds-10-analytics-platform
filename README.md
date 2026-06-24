# Full Analytics Platform — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Data Science · Project 10.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

To run the commands below, copy the files into `data/` (`mkdir -p data && cp -r dataset/* data/`) or point the commands straight at `dataset/`.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Full Analytics Platform — starter

Starter for Square 1 AI **Data Science · Project 10** (capstone). Build the whole stack: raw tables → dbt staging → marts → a Streamlit dashboard.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Get the data
Download `raw_customers.csv`, `raw_products.csv`, `raw_orders.csv` from your project page (Resources → Dataset) into `data/`, then load them into your warehouse (PostgreSQL or DuckDB — see `analytics/profiles.example.yml`).

## Your task
Three tests define the metrics contract — they fail until you implement the stubs in `metrics.py`:
```bash
pytest -q
```
Then build the dbt project and the dashboard:
```bash
cd analytics
dbt build          # runs staging + marts and their tests
cd ..
streamlit run app.py
```

**The layering.** `models/staging/*` are thin and one-to-one with the raw tables (rename, cast, clean the missing `quantity`) — no business logic. `models/marts/*` are the trusted layer: `dim_customer`, `dim_product`, `fct_orders` (grain = one order line, `revenue = quantity * price`), and `revenue_by_segment_month`. The Streamlit app reads the marts and shows KPIs, filters, and a revenue trend — every number must reconcile to a mart.

Each model has TODOs; the `schema.yml` has TODO tests. Full brief, rubric, and references are on your Square 1 project page. MIT licensed.

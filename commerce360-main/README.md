# Commerce360

## Retail & E-Commerce Business Performance Analytics Command Center

Commerce360 is an end-to-end portfolio project that turns **1,067,371 real transaction lines** into a cleaned customer-centric sales model, PostgreSQL-ready star schema, advanced SQL, reproducible Python analytics, 21 interactive visuals, and an 11-page Streamlit executive dashboard.

## Executive Summary

The cleaned model contains **779,425 fulfilled lines, 36,969 orders, 5,878 customers, 4,631 products, and £17.37M revenue**. The top 20% of customers contribute **77.25%** of revenue, Champions contribute **£11.99M**, and the UK contributes **£14.39M**. Returning orders have a higher median value than new-customer orders (£305.28 vs £285.35). A seasonal-naive forecast beat damped-trend ETS in chronological backtesting (6.14% vs 28.15% MAPE).

## Business Problem

Management needs to understand growth, revenue drivers, customer retention and concentration, product/market performance, seasonal demand, anomalies, and near-term outlook—then turn those findings into actions.

## Dataset

[UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), DOI 10.24432/C5CG6D, CC BY 4.0. Historical UK-based non-store retail transactions from Dec 2009 to Dec 2011. See [data dictionary](docs/data_dictionary.md) and [profile](reports/data_profile.md).

## Architecture and Data Pipeline

```mermaid
flowchart LR
  A[UCI XLSX] --> B[Raw profile]
  B --> C[Audited cleaning]
  C --> D[Parquet]
  D --> E[(SQLite / PostgreSQL star schema)]
  D --> F[Python analytics]
  E --> G[SQL analysis]
  F --> H[Plotly visuals]
  F --> I[Streamlit dashboard]
  F --> J[Executive report]
```

The fact grain is one fulfilled invoice-product line. Dimensions cover customer, product, date and geography. See the [ER diagram](docs/er_diagram.md).

## SQL Analytics

The `database/sql/` scripts demonstrate joins, CTEs, subqueries, CASE/filter logic, aggregations, ranking, `LAG`, rolling windows, cohorts, contribution percentages and Pareto analysis.

## Python Analytics and KPI Framework

Pandas and NumPy power cleaning and transformations; SciPy supports distribution tests; statsmodels supports time-series forecasting; Plotly powers interactive visuals. Definitions and caveats live in the [KPI framework](docs/kpi_framework.md).

## Customer, Product and Cohort Analytics

- RFM segmentation: Champions, Loyal, Potential Loyalists, Promising, New, Need Attention, At Risk, Hibernating and Lost rules.
- Customer Pareto and concentration analysis.
- Acquisition-month retention cohorts.
- Product ranking, product performance matrix and filtered market-basket associations.
- Geographic and day/hour demand analysis.

## Statistical Analysis and Forecasting

Order values are heavy-tailed, so a Mann–Whitney U test compares new/returning distributions. Spearman correlation measures purchase frequency and value. Forecasts use chronological train/test evaluation with MAE, RMSE and MAPE; the incomplete terminal month is excluded.

## Dashboard

Run the premium Streamlit app:

```powershell
pip install -r requirements.txt
python -m src.ingestion.download_data
python -m src.cleaning.pipeline
python -m src.transformation.model
streamlit run dashboard/app.py
```

Navigation covers Executive Overview, Revenue, Customer Intelligence, RFM, Cohorts, Products, Geography, Time, Anomalies, Forecasting and Business Insights. Global date and country filters update relevant content.

## Key Findings and Recommendations

1. Protect Champions and Loyal customers; concentration makes retention economically important.
2. Monitor top-customer exposure and build early-warning retention indicators.
3. Protect availability for leading products and test high-lift pairs with controlled experiments.
4. Use seasonal naive as the forecast baseline until more history becomes available.
5. Investigate anomalies by country, product, customer, orders and AOV before assigning causes.

## Strongest Visuals

- [Revenue trend](visuals/01_revenue_trend.html)
- [Revenue decomposition](visuals/04_revenue_decomposition.html)
- [Customer Pareto](visuals/09_pareto_curve.html)
- [Cohort retention](visuals/10_cohort_heatmap.html)
- [Product matrix](visuals/12_product_matrix.html)
- [Forecast](visuals/20_revenue_forecast.html)

## Technologies

Python, Pandas, NumPy, SciPy, statsmodels, SQLAlchemy, SQLite, PostgreSQL SQL, Plotly, Streamlit, Pytest and Jupyter.

## Project Structure

`data/` source and outputs · `database/` schema/SQL/views · `src/` pipeline and analytics · `dashboard/` Streamlit · `notebooks/` reproducible story · `reports/` profiles/review · `visuals/` interactive exports · `tests/` validation · `docs/` portfolio handoff.

## Future Improvements

Add margin/inventory/channel data, distinguish wholesale/customer types, deploy PostgreSQL orchestration, add data-quality monitoring, and run controlled cross-sell/retention experiments.

# Architecture and Analysis Decisions

1. **Dataset:** UCI Online Retail II was chosen over the one-year subset because 1.07M real lines and two years improve cohort, seasonality and backtest credibility. It is publicly accessible and CC BY 4.0.
2. **Metric scope:** The primary fact contains fulfilled positive sales with known customer IDs. This is required for coherent customer analytics; excluded lines remain quantified.
3. **Outliers:** Valid extreme transactions are retained. Wholesale retail is heavy-tailed, so automatic deletion would bias revenue and customer value.
4. **Model:** A star schema keeps fact grain explicit and supports simple BI joins. SQLite is the zero-configuration local runtime; PostgreSQL DDL and SQL are first-class deliverables.
5. **Forecast:** Chronological holdout only. Seasonal naive competes with damped-trend ETS; complexity is not rewarded. Incomplete December 2011 is excluded.
6. **Statistics:** Mann–Whitney is used because order values are heavy-tailed; Spearman measures monotonic frequency/value association. Neither is framed causally.
7. **Dashboard:** Streamlit + Plotly provides a version-controlled, interactive 11-page BI application with global date and country filters.


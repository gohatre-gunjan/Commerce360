# Commerce360 Project Interview Guide

1. **Walk me through the project.** I took 1.07M UCI invoice lines through profiling, auditable cleaning, a star schema, SQL/Python analytics, validation, 21 visuals, and an 11-page Streamlit dashboard, ending with evidence-backed recommendations.
2. **Why this dataset?** It is real, public, licensed, over one million rows, customer/product/geography/time complete, and has two years for cohorts and forecast backtesting.
3. **What was the business decision?** Help management monitor performance, diagnose movements, prioritize customers/products/markets, and plan near-term demand.
4. **What were the biggest quality issues?** Missing customer IDs, duplicates, cancellations/returns, non-positive values, inconsistent strings, heavy tails, and a partial terminal month.
5. **Why exclude unknown customers?** Customer-level metrics require identity. I quantify the exclusion and avoid presenting the model as total statutory revenue.
6. **Why not delete outliers?** Large wholesale orders are plausible business activity. I retained valid rows and used robust anomaly methods.
7. **Why a star schema?** It makes one-line fact grain explicit, centralizes dimensions, simplifies BI joins, and supports indexes.
8. **What is the fact grain?** One fulfilled invoice-product line with known customer identity.
9. **Why SQLite and PostgreSQL?** SQLite gives reviewers zero-config execution; PostgreSQL DDL and SQL demonstrate production-oriented modeling.
10. **How did you calculate revenue?** Quantity × unit price, summed over fulfilled positive sales with identified customers.
11. **How did you calculate AOV?** Revenue divided by distinct invoice IDs, not average line revenue.
12. **How did you calculate repeat rate?** Customers with more than one distinct invoice divided by identified customers.
13. **What is RFM?** Recency, frequency and monetary value scored into actionable lifecycle/value segments.
14. **How were RFM scores made robust?** Rank-before-quantile scoring avoids duplicate-edge failures in skewed discrete frequency data.
15. **What is a cohort?** Customers grouped by first-purchase month, with later monthly activity divided by original cohort size.
16. **How did you avoid cohort look-ahead?** First purchase is fixed from observed history; each later month is indexed forward only.
17. **What did Pareto show?** The top 20% of customers generated 77.25% of fulfilled identified-customer revenue.
18. **How did you analyze revenue drivers?** I decomposed revenue = orders × AOV into order-volume, AOV and interaction effects that reconcile exactly.
19. **How did you identify anomalies?** A centered 28-day rolling median and MAD produced robust z-scores; |z| > 3.5 flags unusual days.
20. **Why MAD rather than standard z-score?** Revenue is heavy-tailed, so median/MAD resists distortion from the peaks being detected.
21. **How did you investigate anomalies?** The module surfaces date, revenue, orders and customers; the dashboard supports country drill-down and the report requires product/customer/AOV follow-up.
22. **Why Mann–Whitney?** Order values are skewed and outlier-heavy, so a rank-based distribution comparison is safer than assuming normality.
23. **What was the statistical result?** Returning-order median was £305.28 versus £285.35 for new customers; p<0.001, association only.
24. **Why Spearman correlation?** Frequency/value relation is monotonic and skewed. Spearman ρ=0.858 avoids a linear-normal assumption.
25. **How did you validate the forecast?** Chronological holdout with MAE, RMSE and MAPE, comparing seasonal naive with damped-trend ETS.
26. **Why choose the simpler forecast?** Seasonal naive won at 6.14% MAPE versus 28.15%; complexity without better out-of-sample accuracy is not useful.
27. **How did you handle partial December 2011?** It is visible as source coverage but removed from forecast training and evaluation.
28. **What is the most important finding?** Customer concentration: top 20% generate 77.25%, making retention both an opportunity and risk.
29. **What would you add with more data?** Margin, inventory, promotions, acquisition channel, customer type, shipping and experiment assignments.
30. **How would you productionize it?** Orchestrated incremental loads, PostgreSQL/dbt tests, data contracts, scheduled metric extracts, monitoring, CI, secrets, deployment and ownership SLAs.
31. **How did you test correctness?** Seven tests cover exclusion logic, duplicates, KPI reconciliation, RFM completeness, cohort month zero, decomposition identity and period comparisons.
32. **How would you measure recommendation impact?** Pre-register cohort-level retention/AOV metrics and run controlled holdout tests for lifecycle and cross-sell interventions.


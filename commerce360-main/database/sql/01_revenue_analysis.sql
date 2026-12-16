-- Monthly revenue, MoM growth, and rolling metrics (PostgreSQL)
WITH monthly AS (
 SELECT date_trunc('month', invoice_date)::date AS month, SUM(gross_revenue) AS revenue,
        COUNT(DISTINCT invoice_id) AS orders
 FROM fact_sales GROUP BY 1
), enriched AS (
 SELECT *, LAG(revenue) OVER (ORDER BY month) AS prior_revenue,
   SUM(revenue) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_3m,
   SUM(revenue) OVER (ORDER BY month ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) AS rolling_12m
 FROM monthly
)
SELECT *, (revenue-prior_revenue)/NULLIF(prior_revenue,0) AS mom_growth FROM enriched ORDER BY month;


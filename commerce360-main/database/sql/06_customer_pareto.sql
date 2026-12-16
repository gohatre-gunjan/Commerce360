WITH value AS (SELECT customer_key,SUM(gross_revenue) revenue FROM fact_sales GROUP BY 1), ranked AS (
 SELECT *,ROW_NUMBER() OVER(ORDER BY revenue DESC)::numeric/COUNT(*) OVER() customer_pct,
 SUM(revenue) OVER(ORDER BY revenue DESC)/SUM(revenue) OVER() revenue_pct FROM value)
SELECT * FROM ranked ORDER BY revenue DESC;


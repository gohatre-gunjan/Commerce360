WITH geo_customer AS (
 SELECT g.country,c.customer_id,COUNT(DISTINCT f.invoice_id) orders,SUM(f.gross_revenue) revenue
 FROM fact_sales f JOIN dim_geography g USING(geography_key) JOIN dim_customer c USING(customer_key) GROUP BY 1,2
)
SELECT country,SUM(revenue) revenue,SUM(orders) orders,COUNT(*) customers,
 SUM(revenue)/NULLIF(SUM(orders),0) aov,
 COUNT(*) FILTER(WHERE orders>1)::numeric/COUNT(*) repeat_rate
FROM geo_customer GROUP BY country ORDER BY revenue DESC;


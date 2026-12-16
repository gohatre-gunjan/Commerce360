WITH monthly_product AS (
 SELECT p.stock_code,p.description,date_trunc('month',f.invoice_date) month,SUM(f.gross_revenue) revenue
 FROM fact_sales f JOIN dim_product p USING(product_key) GROUP BY 1,2,3
), momentum AS (
 SELECT *,LAG(revenue) OVER(PARTITION BY stock_code ORDER BY month) prior_revenue,
 RANK() OVER(PARTITION BY month ORDER BY revenue DESC) revenue_rank,
 revenue/SUM(revenue) OVER(PARTITION BY month) revenue_share
 FROM monthly_product
)
SELECT *,revenue-prior_revenue revenue_change,(revenue-prior_revenue)/NULLIF(prior_revenue,0) growth FROM momentum ORDER BY month DESC,revenue_rank;


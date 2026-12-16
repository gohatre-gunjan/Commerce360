WITH customer_orders AS (
 SELECT c.customer_id, COUNT(DISTINCT f.invoice_id) orders, SUM(f.gross_revenue) revenue,
        MIN(f.invoice_date) first_purchase, MAX(f.invoice_date) last_purchase
 FROM fact_sales f JOIN dim_customer c USING(customer_key) GROUP BY c.customer_id
)
SELECT COUNT(*) customers, COUNT(*) FILTER (WHERE orders>1) returning_customers,
 COUNT(*) FILTER (WHERE orders>1)::numeric/COUNT(*) repeat_purchase_rate,
 AVG(orders) purchase_frequency, AVG(revenue) average_customer_value,
 AVG(last_purchase-first_purchase) average_tenure
FROM customer_orders;


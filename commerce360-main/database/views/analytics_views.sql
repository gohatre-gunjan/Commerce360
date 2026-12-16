CREATE OR REPLACE VIEW vw_order_summary AS SELECT invoice_id,MIN(invoice_date) order_timestamp,customer_key,geography_key,SUM(quantity) items,SUM(gross_revenue) revenue FROM fact_sales GROUP BY invoice_id,customer_key,geography_key;


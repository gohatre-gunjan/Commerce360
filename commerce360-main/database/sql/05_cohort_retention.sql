WITH activity AS (
 SELECT DISTINCT c.customer_id,date_trunc('month',f.invoice_date)::date activity_month,
   date_trunc('month',MIN(f.invoice_date) OVER(PARTITION BY c.customer_id))::date cohort_month
 FROM fact_sales f JOIN dim_customer c USING(customer_key)
), indexed AS (
 SELECT *,12*(EXTRACT(YEAR FROM activity_month)-EXTRACT(YEAR FROM cohort_month))+
   EXTRACT(MONTH FROM activity_month)-EXTRACT(MONTH FROM cohort_month) cohort_index FROM activity
), counts AS (SELECT cohort_month,cohort_index,COUNT(*) customers FROM indexed GROUP BY 1,2)
SELECT *,customers::numeric/FIRST_VALUE(customers) OVER(PARTITION BY cohort_month ORDER BY cohort_index) retention_rate FROM counts ORDER BY 1,2;


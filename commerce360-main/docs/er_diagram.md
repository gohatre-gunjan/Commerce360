# Commerce360 Star Schema

```mermaid
erDiagram
  DIM_CUSTOMER ||--o{ FACT_SALES : customer_key
  DIM_PRODUCT ||--o{ FACT_SALES : product_key
  DIM_DATE ||--o{ FACT_SALES : date_key
  DIM_GEOGRAPHY ||--o{ FACT_SALES : geography_key
  FACT_SALES { bigint transaction_id PK
    varchar invoice_id
    int quantity
    numeric unit_price
    numeric gross_revenue }
```

The fact table grain is one fulfilled invoice-product line. Dimensions contain one row per customer, product, calendar date, and country. A star schema was selected because it keeps BI joins simple, makes metric grain explicit, and supports indexed slicing without duplicating descriptive fields in the fact.

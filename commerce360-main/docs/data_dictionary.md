# Data Dictionary

Source: [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), DOI 10.24432/C5CG6D, CC BY 4.0. The official source reports 1,067,371 transaction lines from a UK-based non-store retailer between Dec 2009 and Dec 2011.

| Field | Type | Grain / meaning |
|---|---|---|
| transaction_id | bigint | Generated unique cleaned invoice-line key |
| invoice_id | string | Order/invoice identifier; `C` prefix marks cancellation in raw data |
| stock_code | string | Product business key |
| description | string | Normalized product label |
| quantity | integer | Positive units on a retained fulfilled line |
| invoice_date | timestamp | Invoice creation time; source timezone is not provided |
| unit_price | decimal | Price per unit in GBP |
| customer_id | string | Stable customer identifier when present |
| country | string | Customer country label |
| gross_revenue | decimal | `quantity × unit_price`; fulfilled positive sales, not margin or statutory net sales |
| is_cancelled | boolean | Raw invoice cancellation flag; false in retained fact |

Known limitations: no cost/margin, promotions, channel, shipping, product category, acquisition source, customer demographics, currency-conversion data, or explicit timezone. December 2011 is partial.


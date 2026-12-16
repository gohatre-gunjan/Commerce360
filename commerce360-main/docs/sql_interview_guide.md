# SQL Interview Guide

The strongest query files are in `database/sql/`. Use these 15 talking points.

| # | Business question | SQL concepts | How to explain the answer |
|---:|---|---|---|
| 1 | What is monthly revenue? | `date_trunc`, `SUM`, `GROUP BY` | Aggregate invoice lines to a comparable calendar grain. |
| 2 | What is MoM growth? | CTE, `LAG`, `NULLIF` | Compare with the immediately prior complete month and protect division by zero. |
| 3 | What is rolling 3M revenue? | Window frame | Smooth short-term noise using two preceding rows plus current month. |
| 4 | What is rolling 12M revenue? | Window frame | Show trailing annual scale where 12 months exist. |
| 5 | Who is returning? | `COUNT(DISTINCT)`, filtered count | Define returning as more than one distinct order. |
| 6 | What is repeat rate? | Conditional aggregation | Divide returning customers by all identified customers. |
| 7 | What is customer tenure? | `MIN`, `MAX`, interval average | Measure observed first-to-last purchase span, not lifetime. |
| 8 | Which products rank highest? | `RANK` partition | Rank revenue inside each month without losing detail. |
| 9 | What share does each product contribute? | Sum-over-sum window | Keep row-level product totals and compute percent of month. |
| 10 | Which products gain momentum? | Partitioned `LAG` | Compare each SKU only with its own previous month. |
| 11 | Which country leads? | Multi-table joins | Join fact to geography/customer dimensions at stable keys. |
| 12 | What is country AOV? | Ratio of sums | Divide country revenue by distinct orders, not average line value. |
| 13 | What is country repeat rate? | Two-stage CTE | Aggregate customer-country orders first to avoid line duplication. |
| 14 | What is cohort retention? | Window `MIN`, month index, `FIRST_VALUE` | Anchor each customer to first purchase and compare later activity to month 0. |
| 15 | How concentrated is revenue? | `ROW_NUMBER`, cumulative `SUM` | Sort customers by value and compare cumulative customer/revenue shares. |

In interviews, start with the business definition and grain, then explain the SQL pattern, validation check and caveat. Avoid describing syntax without the decision it supports.


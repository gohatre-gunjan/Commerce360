# Raw Data Profile

## Dataset and grain

UCI Online Retail II contains **1,067,371 invoice-product lines** and 8 source columns across two worksheets. Its grain is one product line on an invoice, not one order. The source covers **December 1, 2009 through December 9, 2011** and occupies approximately 193 MB in memory when loaded with Pandas.

## High-signal quality findings

| Finding | Evidence | Risk | Treatment |
|---|---:|---|---|
| Missing customer IDs | 243,007 raw lines (source-field null count) | Customer/RFM/cohort metrics cannot assign these sales to people | Excluded from the customer-centric fact model; documented as a coverage limitation |
| Exact duplicate rows | 34,335 | Would inflate orders, units and revenue | Deterministically removed before other exclusions |
| Cancellations/returns/non-positive sales | 25,123 after duplicate precedence | Gross fulfilled-sales KPIs would be distorted | Excluded from fulfilled-sales fact; rule remains explicit and auditable |
| Historical endpoint is partial | December 2011 ends on Dec 9 | Full-month comparisons and forecasts can be misleading | Forecast pipeline excludes incomplete terminal month |
| Extreme quantities and values | Heavy-tailed wholesale behavior is present | Blind outlier deletion would erase legitimate commercial activity | Retained when otherwise valid; robust MAD used for anomaly detection |

## Raw fields

Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country. Types are normalized during cleaning because the two worksheets use legacy header conventions.

## Distribution and validity review

- Invoice identifiers beginning with `C` represent cancellations according to UCI.
- Negative quantities are usually return/cancellation behavior, not malformed numeric data.
- Zero or negative unit prices cannot represent fulfilled revenue and are excluded from the sales fact.
- Product descriptions contain whitespace/case inconsistencies; values are trimmed and uppercased.
- `EIRE` is standardized to `Ireland` for geography consistency.
- Customer IDs are identifiers, never treated as numeric measures.

The machine-readable profile is saved in `data/outputs/raw_profile.json`.


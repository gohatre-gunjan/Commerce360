# Before vs After Cleaning

| Measure | Before | After | Change |
|---|---:|---:|---:|
| Invoice lines | 1,067,371 | 779,425 | -287,946 |
| Retained share | — | 73.02% | — |
| Known customers | — | 5,878 | — |
| Fulfilled orders | — | 36,969 | — |
| Products | — | 4,631 | — |
| Fulfilled revenue | — | £17,374,804.27 | — |

## Exclusion waterfall

Rules are mutually exclusive by precedence so counts reconcile exactly:

1. 34,335 exact duplicate rows.
2. 25,123 cancellations, returns, or non-positive sales after duplicate removal.
3. 228,488 otherwise eligible lines without a customer identifier.
4. 779,425 retained fulfilled sales lines.

The project uses a customer-centric fulfilled-sales definition because RFM, repeat purchase, Pareto and cohorts require stable customer identity. This means the reported revenue is not company statutory net revenue. Missing-customer sales and cancellations should be analyzed separately if the business decision is total merchandise flow rather than identified-customer performance.


# Commerce360 Executive Business Review

## Executive Summary

- **The identified-customer business generated £17.37M from 36,969 fulfilled orders.** AOV was £469.98 and the average customer placed 6.29 orders over the two-year observation window.
- **Revenue is valuable but concentrated.** The top 20% of customers generated 77.25% of revenue; the top 1% generated 31.96%. Protecting high-value relationships is therefore commercially important and a concentration risk.
- **Retention is a strong economic lever.** 72.39% of identified customers ordered more than once. Returning-order median value (£305.28) exceeded new-customer median (£285.35), with a statistically detectable distribution difference (Mann–Whitney p<0.001).
- **Forecast uncertainty should be handled conservatively.** Seasonal naive beat damped-trend exponential smoothing in chronological backtesting (6.14% vs 28.15% MAPE). The simpler model is the appropriate benchmark given only two years of monthly history.

## Scale is healthy, but November peaks require operating readiness

The portfolio produced £17,374,804 in fulfilled positive sales from 10.51M units. November 2010 was the highest complete month at £1.17M, 2,587 orders and 1,607 active customers. Management should plan inventory and service capacity using the observed seasonal curve, but the data cannot prove that a specific event such as Black Friday caused the peak.

[Revenue trend](../visuals/01_revenue_trend.html)

## Customer concentration makes retention both an opportunity and a risk

The highest-value 20% of customers produced 77.25% of revenue, while the top 1% alone produced 31.96%. Champions represent 1,473 customers and £11.99M revenue. A tiered retention program should prioritize service recovery, replenishment reminders and early-warning monitoring for these customers, while avoiding blanket discounting that could erode value.

[Pareto curve](../visuals/09_pareto_curve.html) · [RFM segments](../visuals/07_rfm_segments.html)

## Product and market performance are similarly concentrated

The United Kingdom generated £14.39M from 33,541 orders and 5,350 customers. The top product, `22423 — REGENCY CAKESTAND 3 TIER`, generated £277,656 from 24,124 units across 3,317 orders. The recommendation is to protect availability for proven leaders while monitoring dependence on a single home market and validating whether product-pair tests generate incremental rather than merely correlated sales.

[Product matrix](../visuals/12_product_matrix.html) · [Country ranking](../visuals/15_country_ranking.html)

## Statistical evidence supports—but does not prove—customer strategy

Returning orders have a higher median value than new-customer orders (£305.28 vs £285.35). A Mann–Whitney test detects a distribution difference (p=3.27×10⁻⁹), and purchase frequency correlates strongly with customer revenue (Spearman ρ=0.858). These are associations in observational data, not causal estimates; tenure and wholesale status may explain part of the effect.

[Distribution comparison](../visuals/08_customer_value_matrix.html)

## Recommended next steps

1. Protect Champions and Loyal customers with service-level monitoring and targeted lifecycle programs; track incremental retention by cohort.
2. Treat customer concentration as a risk metric: review top-1%, top-5% and top-20% exposure monthly.
3. Maintain availability for product 22423 and other star products, then test high-lift basket pairs with holdouts to estimate incremental AOV.
4. Use seasonal-naive forecasting as the planning baseline until more history or causal drivers are available.
5. Investigate each robust daily anomaly by customer, country, product, order volume and AOV before operationalizing an explanation.

## Further questions

- Are missing-customer transactions concentrated in specific countries or periods?
- Which high-value customers are wholesale accounts versus end consumers?
- What are gross margin and inventory constraints by product?
- Which acquisition channels produce the strongest 90-day retention?

## Caveats and assumptions

This report uses UCI Online Retail II historical data ending December 9, 2011. The final month is incomplete. Revenue is GBP fulfilled positive sales with known customer IDs; it excludes cancellations, returns, non-positive prices and missing-customer lines. There is no margin, channel, promotion, cost, inventory, customer demographic or explicit timezone field.


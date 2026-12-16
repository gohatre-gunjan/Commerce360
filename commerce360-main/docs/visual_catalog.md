# Visual Catalog

Each chart is an interactive HTML file in `visuals/`.

| # | Business question | Visual and rationale | Measured finding / implication |
|---:|---|---|---|
| 1 | How is revenue performing? | Line + rolling mean shows shape and underlying movement | Monthly revenue peaked at £1.17M in Nov 2010 |
| 2 | Orders or AOV drove movement? | Indexed lines compare unlike units honestly | Separates demand volume from basket economics |
| 3 | Is growth seasonal? | Year × month heatmap exposes recurring calendar structure | Month-level swings are material; partial periods need caution |
| 4 | What caused latest change? | Additive waterfall decomposes orders × AOV | Explicit order, AOV and interaction components reconcile |
| 5 | Is the customer base growing? | Stacked new/returning active customers | Shows acquisition and reactivation/retention together |
| 6 | Who funds revenue? | Stacked area shows lifecycle revenue mix | Returning customers have a higher median order value |
| 7 | Which RFM segments matter? | Ranked bar supports priority decisions | Champions generate £11.99M |
| 8 | Which customers combine frequency and spend? | Log scatter reveals clusters and outliers | Frequency and value correlate strongly (Spearman ρ=0.858) |
| 9 | Is revenue concentrated? | Pareto curve directly shows concentration | Top 20% of customers generate 77.25% of revenue |
| 10 | Are cohorts retained? | Cohort heatmap is the correct matrix view | Month-zero baseline and subsequent activity are comparable |
| 11 | Which products lead? | Sorted horizontal bars enable ranking | Regency Cakestand 3 Tier leads at £277.7K |
| 12 | Which product roles exist? | Revenue × units scatter separates stars/niche/weak | Orders and customer counts add operating context |
| 13 | What is purchased together? | Ranked pair bars emphasize lift | Only frequent, lift >1.05 pairs are shown |
| 14 | Where is revenue generated? | Choropleth supports spatial scanning | UK contributes £14.39M and dominates the portfolio |
| 15 | Which markets rank highest? | Bar chart enables precise comparison | Ranking complements the map |
| 16 | When do customers buy? | Day × hour heatmap shows dense time pattern | Supports staffing/campaign scheduling without holiday claims |
| 17 | Which months are typically strong? | Calendar-month bars summarize seasonality | Historical average, not a causal holiday attribution |
| 18 | Which days are unusual? | Line + robust anomaly markers | 18 daily anomalies detected with rolling MAD |
| 19 | Which operating levers moved? | Diverging driver bars show direction | Order count, AOV and items/order are separated |
| 20 | What might happen next? | Actual + forecast + interval | Seasonal naive wins backtest at 6.14% MAPE |
| 21 | Where should management focus? | Revenue-growth quadrant matrix | Separates invest/protect/explore/monitor decisions |


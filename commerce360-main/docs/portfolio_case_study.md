# Commerce360 Portfolio Case Study

## Situation

A fictional retail management team needed one trusted view of commercial performance across revenue, customers, products, markets and time.

## Business Questions

Is revenue growing, what drives movement, who creates value, are customers returning, where is concentration risk, which products/markets matter, what periods are unusual, and what should management do next?

## Data

UCI Online Retail II: 1,067,371 real invoice lines, eight source fields, Dec 2009–Dec 2011. The cleaned customer-centric fact retains 779,425 lines.

## Approach

I profiled raw quality, built an auditable cleaning pipeline, designed a star schema, wrote PostgreSQL analytical SQL, implemented reusable Python metric modules, validated key calculations with tests, created 21 interactive visuals, and assembled an 11-page Streamlit command center.

## Analysis

The project covers revenue decomposition, RFM, Pareto concentration, cohorts, product momentum, market basket associations, geography, day/hour seasonality, robust anomaly detection, non-parametric statistical tests and chronological forecast backtesting.

## Key Findings

- £17.37M fulfilled revenue from 36,969 orders and 5,878 identified customers.
- Top 20% of customers generate 77.25% of revenue; top 1% generate 31.96%.
- Champions contribute £11.99M.
- UK contributes £14.39M.
- Product 22423 leads with £277.7K revenue.
- Returning-order median is £305.28 versus £285.35 for new customers.
- Seasonal naive achieves 6.14% backtest MAPE and outperforms ETS.

## Recommendations

Protect high-value customers, monitor concentration, preserve availability for stars, test—not assume—cross-sell incrementality, use simple forecast baselines, and investigate anomalies before assigning business causes.

## Results

The result is a reproducible portfolio asset spanning raw data to executive decision support, with metrics shared across SQL, tests, visual exports and the dashboard.

## Limitations

Historical data, partial Dec 2011, anonymous sales excluded from customer analytics, GBP only, no margin/inventory/channel/category/promotion/customer demographic data, and no causal experimental design.


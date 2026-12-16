# Project Status

## Completed

- Official UCI dataset download, raw profiling and reproducible cleaning
- Before/after reconciliation and documented limitations
- SQLite star schema plus PostgreSQL DDL, indexes and analytical SQL
- Revenue, KPI, customer, RFM, cohort, Pareto, product, basket, geography, time, anomaly, statistical and forecast analysis
- 21 exportable interactive Plotly visuals
- 11-page Streamlit dashboard and one-page executive overview
- Executive review, data dictionary, KPI framework, visual catalog and portfolio documentation
- Automated tests: 7 passing

## Currently Building

None.

## Remaining

- Optional deployment to Streamlit Community Cloud
- Optional PostgreSQL load in a hosted environment
- Optional PNG export where a compatible Chrome/Kaleido runtime is configured

## Problems Found

- 228,488 otherwise eligible lines lack customer identity after higher-priority exclusions.
- December 2011 is partial and is excluded from forecast training/evaluation.
- No margin, inventory, channel, category or marketing data exists.

## Decisions Made

See `DECISIONS.md`.

## How To Run

```powershell
python -m src.ingestion.download_data
python -m src.cleaning.pipeline
python -m src.transformation.model
python -m src.visualization.build_visuals
streamlit run dashboard/app.py
pytest -q
```


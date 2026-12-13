# System Design

## Overview

A small, reproducible analytics pipeline for road-freight dispatch operations.
Each stage is a single script with one responsibility, so the flow is easy to
follow, test and extend.

```
generate_data.py        clean_data.py         validate_data.py
      │                       │                       │
      ▼                       ▼                       ▼
 data/raw/*.csv  ──►  data/processed/*.csv  ──►  quality gate
                              │
              ┌───────────────┼────────────────┐
              ▼               ▼                ▼
      notebooks/ (EDA)   sql/ (analysis)   powerbi/ (dashboard)
```

## Stages

1. **Generate** — `src/generate_data.py` creates a synthetic dataset
   (depots, drivers, vehicles, jobs) with a fixed random seed. Lane distances
   use approximate real road distances between Australian capital cities;
   transit time assumes roughly 700 km per day.
2. **Clean** — `src/clean_data.py` parses dates, removes duplicates,
   standardises text and adds derived metrics (`transit_days`, `delay_days`,
   `on_time`).
3. **Validate** — `src/validate_data.py` checks required columns, unique IDs,
   positive weights/distances, valid statuses and complete delivery dates.
   The same checks run in the pytest suite.
4. **Analyse** — exploratory analysis in `notebooks/`, repeatable analytical
   questions in `sql/analysis_queries.sql` against the schema in
   `sql/schema.sql`.
5. **Present** — a Power BI dashboard built on the processed data, with
   screenshots kept in `powerbi/dashboard_screenshots/`.

## Design choices

- **Synthetic data** keeps the project shareable: no company data, no privacy
  concerns, and anyone can regenerate the exact dataset.
- **CSV between stages** keeps every step inspectable; the SQL schema shows
  how the same model would live in a relational database.
- **Validation as code** means data-quality rules are tested, not assumed.

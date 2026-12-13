# Business Requirements

## Purpose

Give dispatch and operations managers a clear, repeatable view of freight
performance across the depot network: how many jobs run, where delays happen,
and whether service levels meet target — without manual spreadsheet work.

> This project uses synthetic data modelled on road-freight operations.
> The requirements below describe the business problem the analytics solve.

## Stakeholders

| Stakeholder | What they need |
|---|---|
| Dispatch manager | Daily job volume, jobs at risk of late delivery |
| Depot manager | Depot-level on-time performance vs target |
| Operations manager | Network KPIs, lane profitability signals, capacity use |
| Data / BI analyst | Clean, validated, documented data to build on |

## Business questions

1. What is the on-time delivery rate, overall and by depot?
2. Which lanes (origin → destination) carry the most volume and weight?
3. Where do delays concentrate — by depot, lane, freight type or distance?
4. How is workload distributed across drivers and vehicles?
5. How well is vehicle capacity utilised?
6. Is job volume trending up or down month to month?

## Functional requirements

- **FR1** Generate a reproducible synthetic dataset covering depots, drivers,
  vehicles and jobs (`src/generate_data.py`, configured by
  `config/simulation_config.yaml`).
- **FR2** Clean and standardise raw data with derived performance metrics
  (`src/clean_data.py`).
- **FR3** Validate data quality automatically; fail loudly on bad data
  (`src/validate_data.py`, `sql/data_quality_checks.sql`).
- **FR4** Load cleaned data into a relational database with documented
  schema, indexes and reporting views (`sql/`, `src/load_data.py`).
- **FR5** Answer the business questions with repeatable SQL queries
  (`sql/analysis_queries.sql`) and exploratory notebooks (`notebooks/`).
- **FR6** Present KPIs in a Power BI dashboard (`powerbi/`), using the
  definitions in `docs/kpi_dictionary.md` and `config/business_rules.yaml`.

## Non-functional requirements

- **Reproducibility:** fixed random seed; one command runs the pipeline
  (`python src/run_pipeline.py`).
- **Honesty:** synthetic data is labelled as synthetic everywhere it appears.
- **Testability:** validation and business rules covered by pytest and CI.
- **Portability:** runs locally with Python + SQLite; no paid services.

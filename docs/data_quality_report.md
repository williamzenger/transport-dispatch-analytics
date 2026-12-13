# Data Quality Report

> Generated from the synthetic dataset (seed 42, `config/simulation_config.yaml`).
> Re-run `python src/run_pipeline.py` to refresh; validation rules live in
> `src/validate_data.py` and `sql/data_quality_checks.sql`.

## Dataset snapshot

| Table | Rows |
|---|---|
| depots | 6 |
| drivers | 72 |
| vehicles | 60 |
| jobs | 2,000 |

## Checks performed

| Check | Result |
|---|---|
| Required columns present in every table | ✅ Pass |
| Unique IDs (drivers, vehicles, jobs) | ✅ Pass |
| Positive weight and distance on all jobs | ✅ Pass |
| Status values within {delivered, in_transit, cancelled} | ✅ Pass |
| Delivered jobs all have an actual delivery date | ✅ Pass |
| No delivery/planned dates before pickup | ✅ Pass |
| Job weight within assigned vehicle capacity | ✅ Pass |
| Driver home depot matches job origin | ✅ Pass (by construction) |

## Known limitations of the synthetic data

- Dates are day-grain only; no pickup/delivery times.
- Delay is simulated with a simple distribution, not real delay causes
  (weather, breakdowns, traffic).
- Every job has exactly one driver and one vehicle; no relay/changeover legs.
- No cost or revenue fields, so profitability analysis is out of scope.

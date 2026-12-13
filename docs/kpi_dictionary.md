# KPI Dictionary

Definitions follow `config/business_rules.yaml`. "Delivered jobs" excludes
cancelled and in-transit jobs unless stated otherwise.

| KPI | Definition | Formula | Target |
|---|---|---|---|
| On-time delivery % | Share of delivered jobs delivered on or before the planned date | `on-time delivered jobs / delivered jobs × 100` | ≥ 95% |
| Average delay (days) | Mean lateness across delivered jobs (negative = early) | `AVG(actual_delivery_date − planned_delivery_date)` | ≤ 0 |
| Major-delay % | Share of delivered jobs 2+ days late | `jobs with delay_days ≥ 2 / delivered jobs × 100` | ≤ 2% |
| Job volume | Jobs picked up in the period (excl. cancelled) | `COUNT(jobs)` | — |
| Total kilometres | Sum of lane distances for completed work | `SUM(distance_km)` | — |
| Total freight weight | Sum of job weights | `SUM(weight_kg)` | — |
| Average transit days | Mean pickup → delivery time, delivered jobs | `AVG(actual_delivery_date − pickup_date)` | — |
| Vehicle capacity utilisation % | How full vehicles run, by type | `AVG(weight_kg / capacity_kg × 100)` | — |
| Cancellation rate % | Share of all jobs cancelled | `cancelled jobs / all jobs × 100` | — |
| Jobs per driver | Workload distribution across drivers | `delivered jobs / active drivers` | — |

## Notes

- Date grain is one day; intraday timing is out of scope for this dataset.
- Depot KPIs attribute a job to its **origin** depot (where it was dispatched).
- Lane KPIs group by origin → destination pair.

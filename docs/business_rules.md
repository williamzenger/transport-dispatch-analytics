# Business Rules

Plain-English version of `config/business_rules.yaml`, which is the single
source of truth used by the Python validation, SQL views and Power BI measures.

## Delivery performance

- **On time:** a delivered job is on time when the actual delivery date is on
  or before the planned delivery date (`delay_days <= 0`).
- **Minor delay:** delivered 1 day late (`delay_days = 1`).
- **Major delay:** delivered 2 or more days late (`delay_days >= 2`).
- Cancelled and in-transit jobs are excluded from on-time calculations.

## Job lifecycle

- A job is created at an origin depot and assigned a driver and vehicle based
  at that depot.
- Status moves `in_transit → delivered`, or `→ cancelled` before delivery.
- A delivered job must have an actual delivery date; other statuses must not
  be counted as delivered.

## Data validity

- Weight and distance must be positive.
- Job weight must not exceed the assigned vehicle's capacity.
- Licence classes are HR, HC or MC.
- Planned and actual delivery dates cannot be before the pickup date.

## KPI targets

| KPI | Target |
|---|---|
| On-time delivery rate (network) | ≥ 95% |
| Major-delay share of delivered jobs | ≤ 2% |

See `docs/kpi_dictionary.md` for KPI definitions and formulas.

# Power BI DAX Measures

Measures for `transport_dashboard.pbix`, built on the processed tables
(`jobs`, `drivers`, `vehicles`, `depots`). Definitions follow
`config/business_rules.yaml` and `docs/kpi_dictionary.md`.

```dax
Total Jobs = COUNTROWS ( jobs )

Delivered Jobs =
CALCULATE ( COUNTROWS ( jobs ), jobs[status] = "delivered" )

Cancelled Jobs =
CALCULATE ( COUNTROWS ( jobs ), jobs[status] = "cancelled" )

On-Time Jobs =
CALCULATE (
    COUNTROWS ( jobs ),
    jobs[status] = "delivered",
    jobs[actual_delivery_date] <= jobs[planned_delivery_date]
)

On-Time % = DIVIDE ( [On-Time Jobs], [Delivered Jobs] )

Major Delay Jobs =
CALCULATE (
    COUNTROWS ( jobs ),
    jobs[status] = "delivered",
    DATEDIFF ( jobs[planned_delivery_date], jobs[actual_delivery_date], DAY ) >= 2
)

Major Delay % = DIVIDE ( [Major Delay Jobs], [Delivered Jobs] )

Avg Delay Days =
AVERAGEX (
    FILTER ( jobs, jobs[status] = "delivered" ),
    DATEDIFF ( jobs[planned_delivery_date], jobs[actual_delivery_date], DAY )
)

Total KM = SUM ( jobs[distance_km] )

Total Weight KG = SUM ( jobs[weight_kg] )

Cancellation Rate % = DIVIDE ( [Cancelled Jobs], [Total Jobs] )

On-Time Target % = 0.95
```

## Model notes

- Star schema: `jobs` as the fact table; `depots`, `drivers`, `vehicles` as
  dimensions. Depot is a role-playing dimension (origin and destination) —
  use two depot tables or inactive relationships with `USERELATIONSHIP`.
- Add a dedicated date table for time intelligence (monthly trend, YoY).
- Format `%` measures as percentages with one decimal place.
- Do not use the Q&A visual — Microsoft retired it in February 2027;
  Copilot is the replacement (requires paid Fabric/Premium capacity).

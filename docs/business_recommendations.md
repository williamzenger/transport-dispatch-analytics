# Business Recommendations

> Recommendations are framed against the synthetic dataset and the KPI targets
> in `config/business_rules.yaml`. They demonstrate the decision-making the
> analytics support; figures should be re-derived once real data is connected.

## 1. Plan long-haul delivery promises realistically

If major delays concentrate on the longest lanes, the planned transit time —
not driver performance — is the first suspect. Re-baseline planned delivery
dates using observed transit days by lane, then track on-time % against the
new promise.

## 2. Manage depots against a shared KPI definition

Use one on-time definition everywhere (Python, SQL views, Power BI measures —
all driven by `config/business_rules.yaml`) so depot comparisons are fair and
nobody argues about the maths instead of the operation.

## 3. Watch the delay tail, not just the average

Average delay hides the jobs customers remember. Track major-delay % (≥ 2 days
late, target ≤ 2%) alongside on-time % in the dashboard.

## 4. Match vehicles to job weight bands

Low capacity utilisation on large vehicles, or capacity breaches on small
ones, both point to assignment rules. A simple weight-band rule at dispatch
time lifts utilisation without new fleet.

## 5. Balance driver workload before adding headcount

Jobs-per-driver distribution shows whether late jobs correlate with overloaded
drivers. Rebalancing rosters is cheaper than recruiting.

## 6. Keep data quality automated

Every new data source should pass the same validation gate
(`src/validate_data.py` + `sql/data_quality_checks.sql`) before it reaches the
dashboard. Bad data found by a test is a ticket; bad data found by a manager
is a trust problem.

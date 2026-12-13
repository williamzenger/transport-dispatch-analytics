# Incident Case Studies

> These are **illustrative scenarios** showing how the analytics would be used
> to investigate operational incidents. They are not records of real events;
> the dataset is synthetic.

## Case 1: On-time rate drops at one depot

**Signal:** `vw_depot_kpis` shows one depot's on-time % falling below the 95%
target while the network average holds.

**Investigation:**
1. Split the depot's late jobs by lane (`vw_lane_summary`) — is it one lane or
   everything?
2. Split by freight type and distance band in `notebooks/03_delay_analysis.ipynb`.
3. Check driver workload for the period — a few drivers carrying most jobs
   suggests a rostering gap rather than a road problem.

**Typical findings to test:** a single long-haul lane with unrealistic planned
transit days; refrigerated freight waiting on loading; weekend pickups planned
as if they were weekday linehaul.

## Case 2: Major delays cluster on long-haul lanes

**Signal:** major-delay % (delay ≥ 2 days) is concentrated on lanes over
3,000 km.

**Investigation:**
1. Compare planned transit days vs distance — is the 700 km/day planning
   assumption realistic for the longest lanes?
2. Look at delay distribution, not just the average: a long tail points to
   occasional disruptions; a shifted centre points to a planning problem.

**Typical fix:** adjust planned delivery dates for long-haul lanes (more
realistic promise), which lifts on-time % without changing operations — then
decide whether the customer promise or the operation should change.

## Case 3: Vehicle capacity utilisation is low

**Signal:** average capacity used is well under 50% for one vehicle type.

**Investigation:**
1. Check job weight distribution vs vehicle capacity by type.
2. See whether heavy jobs are assigned to small vehicles (capacity breaches in
   `data_quality_checks.sql` #5) while large vehicles run light.

**Typical fix:** assignment rules that match job weight bands to vehicle types,
or consolidating light jobs on the same lane and day.

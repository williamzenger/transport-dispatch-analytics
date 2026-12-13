-- Transport Dispatch Analytics: reporting views
-- Derived metrics follow config/business_rules.yaml:
--   delay_days = actual - planned delivery date; on time when <= 0;
--   major delay when >= 2 days.

-- One row per job with derived performance metrics.
CREATE VIEW vw_job_performance AS
SELECT
    j.job_id,
    j.origin_depot,
    j.destination_depot,
    j.driver_id,
    j.vehicle_id,
    j.freight_type,
    j.weight_kg,
    j.distance_km,
    j.pickup_date,
    j.planned_delivery_date,
    j.actual_delivery_date,
    j.status,
    CASE WHEN j.status = 'delivered'
         THEN CAST(julianday(j.actual_delivery_date) - julianday(j.pickup_date) AS INTEGER)
    END AS transit_days,
    CASE WHEN j.status = 'delivered'
         THEN CAST(julianday(j.actual_delivery_date) - julianday(j.planned_delivery_date) AS INTEGER)
    END AS delay_days,
    CASE WHEN j.status = 'delivered'
              AND j.actual_delivery_date <= j.planned_delivery_date
         THEN 1 ELSE 0
    END AS on_time
FROM jobs j;

-- KPI summary per origin depot.
CREATE VIEW vw_depot_kpis AS
SELECT
    origin_depot,
    COUNT(*) AS total_jobs,
    SUM(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered_jobs,
    SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled_jobs,
    AVG(CASE WHEN status = 'delivered' THEN on_time END) * 100.0 AS on_time_pct,
    AVG(CASE WHEN status = 'delivered' THEN delay_days END) AS avg_delay_days,
    SUM(distance_km) AS total_km,
    SUM(weight_kg) AS total_weight_kg
FROM vw_job_performance
GROUP BY origin_depot;

-- Lane summary (origin -> destination).
CREATE VIEW vw_lane_summary AS
SELECT
    origin_depot,
    destination_depot,
    COUNT(*) AS jobs,
    AVG(distance_km) AS avg_distance_km,
    SUM(weight_kg) AS total_weight_kg,
    AVG(CASE WHEN status = 'delivered' THEN on_time END) * 100.0 AS on_time_pct
FROM vw_job_performance
WHERE status <> 'cancelled'
GROUP BY origin_depot, destination_depot;

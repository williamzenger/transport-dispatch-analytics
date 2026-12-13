-- Transport Dispatch Analytics: analytical queries
-- Each query answers one operational question. Written for the schema in
-- schema.sql; date arithmetic shown in PostgreSQL style.

-- 1. On-time delivery rate by origin depot
SELECT
    origin_depot,
    COUNT(*) AS delivered_jobs,
    SUM(CASE WHEN actual_delivery_date <= planned_delivery_date THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*) AS on_time_pct
FROM jobs
WHERE status = 'delivered'
GROUP BY origin_depot
ORDER BY on_time_pct DESC;

-- 2. Busiest lanes (origin -> destination) by job count and total weight
SELECT
    origin_depot,
    destination_depot,
    COUNT(*)        AS jobs,
    SUM(weight_kg)  AS total_weight_kg,
    AVG(distance_km) AS avg_distance_km
FROM jobs
WHERE status <> 'cancelled'
GROUP BY origin_depot, destination_depot
ORDER BY jobs DESC
LIMIT 10;

-- 3. Driver workload: jobs and kilometres per driver
SELECT
    d.driver_id,
    d.home_depot,
    COUNT(j.job_id)    AS jobs_completed,
    SUM(j.distance_km) AS total_km
FROM drivers d
JOIN jobs j ON j.driver_id = d.driver_id
WHERE j.status = 'delivered'
GROUP BY d.driver_id, d.home_depot
ORDER BY total_km DESC
LIMIT 10;

-- 4. Average delay (days) by freight type, delivered jobs only
SELECT
    freight_type,
    COUNT(*) AS delivered_jobs,
    AVG(actual_delivery_date - planned_delivery_date) AS avg_delay_days
FROM jobs
WHERE status = 'delivered'
GROUP BY freight_type
ORDER BY avg_delay_days DESC;

-- 5. Monthly job volume trend with running total (window function)
WITH monthly AS (
    SELECT
        DATE_TRUNC('month', pickup_date) AS month,
        COUNT(*) AS jobs
    FROM jobs
    WHERE status <> 'cancelled'
    GROUP BY DATE_TRUNC('month', pickup_date)
)
SELECT
    month,
    jobs,
    SUM(jobs) OVER (ORDER BY month) AS running_total_jobs
FROM monthly
ORDER BY month;

-- 6. Vehicle utilisation: share of capacity used on delivered jobs
SELECT
    v.vehicle_type,
    COUNT(j.job_id) AS jobs_completed,
    AVG(j.weight_kg * 100.0 / v.capacity_kg) AS avg_capacity_used_pct
FROM vehicles v
JOIN jobs j ON j.vehicle_id = v.vehicle_id
WHERE j.status = 'delivered'
GROUP BY v.vehicle_type
ORDER BY avg_capacity_used_pct DESC;

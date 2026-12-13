-- Transport Dispatch Analytics: data-quality checks
-- Each query returns rows only when a problem exists; an empty result
-- means the check passed. Mirrors src/validate_data.py in SQL.

-- 1. Delivered jobs missing an actual delivery date
SELECT job_id, 'delivered job missing actual_delivery_date' AS problem
FROM jobs
WHERE status = 'delivered' AND actual_delivery_date IS NULL;

-- 2. Delivery before pickup (impossible dates)
SELECT job_id, 'actual delivery before pickup' AS problem
FROM jobs
WHERE actual_delivery_date < pickup_date;

-- 3. Planned delivery before pickup
SELECT job_id, 'planned delivery before pickup' AS problem
FROM jobs
WHERE planned_delivery_date < pickup_date;

-- 4. Non-positive weight or distance
SELECT job_id, 'non-positive weight_kg or distance_km' AS problem
FROM jobs
WHERE weight_kg <= 0 OR distance_km <= 0;

-- 5. Jobs heavier than the assigned vehicle's capacity
SELECT j.job_id, 'job weight exceeds vehicle capacity' AS problem
FROM jobs j
JOIN vehicles v ON v.vehicle_id = j.vehicle_id
WHERE j.weight_kg > v.capacity_kg;

-- 6. Driver or vehicle assigned from a different depot than the origin
SELECT j.job_id, 'driver home depot differs from origin depot' AS problem
FROM jobs j
JOIN drivers d ON d.driver_id = j.driver_id
WHERE d.home_depot <> j.origin_depot;

-- 7. Unknown depot codes (referential check beyond foreign keys)
SELECT job_id, 'unknown origin or destination depot' AS problem
FROM jobs
WHERE origin_depot NOT IN (SELECT depot_code FROM depots)
   OR destination_depot NOT IN (SELECT depot_code FROM depots);

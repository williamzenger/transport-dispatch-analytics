-- Transport Dispatch Analytics: indexes
-- Kept separate from schema.sql so they can be applied after bulk loads.

CREATE INDEX idx_jobs_pickup_date   ON jobs (pickup_date);
CREATE INDEX idx_jobs_origin        ON jobs (origin_depot);
CREATE INDEX idx_jobs_destination   ON jobs (destination_depot);
CREATE INDEX idx_jobs_driver        ON jobs (driver_id);
CREATE INDEX idx_jobs_vehicle       ON jobs (vehicle_id);
CREATE INDEX idx_jobs_status        ON jobs (status);
CREATE INDEX idx_drivers_home_depot ON drivers (home_depot);
CREATE INDEX idx_vehicles_home_depot ON vehicles (home_depot);

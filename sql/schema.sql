-- Transport Dispatch Analytics: relational schema
-- Dialect: standard SQL (tested with SQLite / PostgreSQL syntax in mind)

CREATE TABLE depots (
    depot_code  VARCHAR(3) PRIMARY KEY,
    city        VARCHAR(50) NOT NULL,
    state       VARCHAR(3)  NOT NULL
);

CREATE TABLE drivers (
    driver_id     INTEGER PRIMARY KEY,
    driver_name   VARCHAR(100) NOT NULL,
    home_depot    VARCHAR(3) NOT NULL REFERENCES depots (depot_code),
    licence_class VARCHAR(2) NOT NULL,          -- HR, HC, MC
    start_date    DATE NOT NULL
);

CREATE TABLE vehicles (
    vehicle_id   INTEGER PRIMARY KEY,
    rego         VARCHAR(10) NOT NULL UNIQUE,
    home_depot   VARCHAR(3) NOT NULL REFERENCES depots (depot_code),
    vehicle_type VARCHAR(20) NOT NULL,          -- prime_mover, rigid, b_double
    capacity_kg  INTEGER NOT NULL CHECK (capacity_kg > 0)
);

CREATE TABLE jobs (
    job_id                INTEGER PRIMARY KEY,
    origin_depot          VARCHAR(3) NOT NULL REFERENCES depots (depot_code),
    destination_depot     VARCHAR(3) NOT NULL REFERENCES depots (depot_code),
    driver_id             INTEGER NOT NULL REFERENCES drivers (driver_id),
    vehicle_id            INTEGER NOT NULL REFERENCES vehicles (vehicle_id),
    freight_type          VARCHAR(30) NOT NULL,
    weight_kg             INTEGER NOT NULL CHECK (weight_kg > 0),
    distance_km           INTEGER NOT NULL CHECK (distance_km > 0),
    pickup_date           DATE NOT NULL,
    planned_delivery_date DATE NOT NULL,
    actual_delivery_date  DATE,                 -- NULL until delivered
    status                VARCHAR(20) NOT NULL
                          CHECK (status IN ('delivered', 'in_transit', 'cancelled'))
);

CREATE INDEX idx_jobs_pickup_date ON jobs (pickup_date);
CREATE INDEX idx_jobs_origin      ON jobs (origin_depot);
CREATE INDEX idx_jobs_driver      ON jobs (driver_id);

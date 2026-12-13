"""Generate a synthetic road-freight dispatch dataset.

Creates four related tables as CSV files in data/raw/:
    depots.csv   - depot locations
    drivers.csv  - drivers based at each depot
    vehicles.csv - trucks based at each depot
    jobs.csv     - freight jobs (pickup -> delivery) over a date range

All data is synthetic and generated with a fixed random seed so the
dataset is reproducible. No real company data is used.
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

try:
    import yaml
except ImportError:  # config file is optional; defaults below apply
    yaml = None

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
CONFIG_PATH = BASE_DIR / "config" / "simulation_config.yaml"

DEFAULT_CONFIG = {
    "seed": 42,
    "start_date": "2026-01-01",
    "days": 180,
    "n_jobs": 2000,
    "drivers_per_depot": 12,
    "vehicles_per_depot": 10,
    "avg_km_per_day": 700,
}


def load_config(path: Path = CONFIG_PATH) -> dict:
    config = dict(DEFAULT_CONFIG)
    if yaml is not None and path.exists():
        loaded = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        config.update(loaded)
    return config

DEPOTS = [
    ("BNE", "Brisbane", "QLD"),
    ("SYD", "Sydney", "NSW"),
    ("MEL", "Melbourne", "VIC"),
    ("ADL", "Adelaide", "SA"),
    ("PER", "Perth", "WA"),
    ("DRW", "Darwin", "NT"),
]

# Approximate road distances (km) between depot cities, for realism.
DISTANCES_KM = {
    ("BNE", "SYD"): 920, ("BNE", "MEL"): 1680, ("BNE", "ADL"): 2030,
    ("BNE", "PER"): 4310, ("BNE", "DRW"): 3420,
    ("SYD", "MEL"): 880, ("SYD", "ADL"): 1410, ("SYD", "PER"): 3930,
    ("SYD", "DRW"): 3970, ("MEL", "ADL"): 730, ("MEL", "PER"): 3430,
    ("MEL", "DRW"): 3750, ("ADL", "PER"): 2700, ("ADL", "DRW"): 3030,
    ("PER", "DRW"): 4040,
}

FREIGHT_TYPES = ["general", "palletised", "refrigerated", "oversize", "dangerous_goods"]
JOB_STATUSES = ["delivered", "delivered", "delivered", "delivered", "in_transit", "cancelled"]


def distance_km(origin: str, destination: str) -> int:
    if origin == destination:
        return random.randint(20, 180)  # local metro run
    return DISTANCES_KM.get((origin, destination)) or DISTANCES_KM[(destination, origin)]


def build_depots() -> pd.DataFrame:
    return pd.DataFrame(DEPOTS, columns=["depot_code", "city", "state"])


def build_drivers(n_per_depot: int = 12) -> pd.DataFrame:
    rows, driver_id = [], 1
    for code, _, _ in DEPOTS:
        for _ in range(n_per_depot):
            rows.append({
                "driver_id": driver_id,
                "driver_name": f"Driver {driver_id:03d}",
                "home_depot": code,
                "licence_class": random.choice(["HC", "HC", "MC", "MC", "HR"]),
                "start_date": date(2018, 1, 1) + timedelta(days=random.randint(0, 2500)),
            })
            driver_id += 1
    return pd.DataFrame(rows)


def build_vehicles(n_per_depot: int = 10) -> pd.DataFrame:
    rows, vehicle_id = [], 1
    for code, _, _ in DEPOTS:
        for _ in range(n_per_depot):
            rows.append({
                "vehicle_id": vehicle_id,
                "rego": f"{code}{vehicle_id:03d}",
                "home_depot": code,
                "vehicle_type": random.choice(["prime_mover", "prime_mover", "rigid", "b_double"]),
                "capacity_kg": random.choice([12000, 22000, 26000, 42500]),
            })
            vehicle_id += 1
    return pd.DataFrame(rows)


def build_jobs(drivers: pd.DataFrame, vehicles: pd.DataFrame,
               n_jobs: int = 2000, start: date = date(2026, 1, 1),
               days: int = 180, avg_km_per_day: int = 700) -> pd.DataFrame:
    codes = [c for c, _, _ in DEPOTS]
    rows = []
    for job_id in range(1, n_jobs + 1):
        origin = random.choice(codes)
        destination = random.choice(codes)
        pickup = start + timedelta(days=random.randint(0, days))
        dist = distance_km(origin, destination)
        transit_days = max(0, round(dist / avg_km_per_day))
        planned_delivery = pickup + timedelta(days=transit_days)
        status = random.choice(JOB_STATUSES)
        # Actual delivery: mostly on time, sometimes late
        # (~88% on time, 8% one day late, 4% major delay).
        delay = random.choices([0, 1, 2, 3], weights=[88, 8, 3, 1], k=1)[0]
        actual_delivery = planned_delivery + timedelta(days=delay) if status == "delivered" else None
        # Assign a vehicle from the origin depot and keep the load
        # within its capacity, as a real dispatch would.
        vehicle = vehicles[vehicles.home_depot == origin].sample(
            n=1, random_state=random.randint(0, 10**9)).iloc[0]
        rows.append({
            "job_id": job_id,
            "origin_depot": origin,
            "destination_depot": destination,
            "driver_id": int(random.choice(
                drivers.loc[drivers.home_depot == origin, "driver_id"].tolist())),
            "vehicle_id": int(vehicle["vehicle_id"]),
            "freight_type": random.choice(FREIGHT_TYPES),
            "weight_kg": random.randint(200, int(vehicle["capacity_kg"])),
            "distance_km": dist,
            "pickup_date": pickup,
            "planned_delivery_date": planned_delivery,
            "actual_delivery_date": actual_delivery,
            "status": status,
        })
    return pd.DataFrame(rows)


def main() -> None:
    config = load_config()
    random.seed(config["seed"])
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    depots = build_depots()
    drivers = build_drivers(config["drivers_per_depot"])
    vehicles = build_vehicles(config["vehicles_per_depot"])
    jobs = build_jobs(
        drivers, vehicles,
        n_jobs=config["n_jobs"],
        start=date.fromisoformat(str(config["start_date"])),
        days=config["days"],
        avg_km_per_day=config["avg_km_per_day"],
    )
    for name, df in [("depots", depots), ("drivers", drivers),
                     ("vehicles", vehicles), ("jobs", jobs)]:
        path = RAW_DIR / f"{name}.csv"
        df.to_csv(path, index=False)
        print(f"Wrote {len(df):>5} rows -> {path}")


if __name__ == "__main__":
    main()

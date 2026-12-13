"""Data-quality validation for the dispatch dataset.

Each check returns a list of problem descriptions; an empty list means
the check passed. Run as a script to validate data/processed/, or import
the check functions in tests.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

REQUIRED_COLUMNS = {
    "depots": ["depot_code", "city", "state"],
    "drivers": ["driver_id", "home_depot", "licence_class"],
    "vehicles": ["vehicle_id", "home_depot", "capacity_kg"],
    "jobs": ["job_id", "origin_depot", "destination_depot", "driver_id",
             "vehicle_id", "weight_kg", "distance_km", "pickup_date", "status"],
}

VALID_STATUSES = {"delivered", "in_transit", "cancelled"}

# Business-rule thresholds (config/business_rules.yaml is the source of
# truth; these defaults mirror it so the module works standalone).
ON_TIME_MAX_DELAY_DAYS = 0
MAJOR_DELAY_MIN_DAYS = 2


def is_on_time(delay_days: float) -> bool:
    """A delivered job is on time when delay_days <= 0."""
    return delay_days <= ON_TIME_MAX_DELAY_DAYS


def delay_category(delay_days: float) -> str:
    """Classify a delivered job's delay: on_time / minor_delay / major_delay."""
    if delay_days <= ON_TIME_MAX_DELAY_DAYS:
        return "on_time"
    if delay_days < MAJOR_DELAY_MIN_DAYS:
        return "minor_delay"
    return "major_delay"


def check_required_columns(name: str, df: pd.DataFrame) -> list[str]:
    missing = [c for c in REQUIRED_COLUMNS[name] if c not in df.columns]
    return [f"{name}: missing columns {missing}"] if missing else []


def check_unique_ids(name: str, df: pd.DataFrame, id_col: str) -> list[str]:
    dupes = df[id_col].duplicated().sum()
    return [f"{name}: {dupes} duplicate {id_col} values"] if dupes else []


def check_jobs(jobs: pd.DataFrame) -> list[str]:
    problems = []
    if (jobs["weight_kg"] <= 0).any():
        problems.append("jobs: non-positive weight_kg found")
    if (jobs["distance_km"] <= 0).any():
        problems.append("jobs: non-positive distance_km found")
    bad_status = set(jobs["status"].dropna().unique()) - VALID_STATUSES
    if bad_status:
        problems.append(f"jobs: unexpected status values {bad_status}")
    delivered = jobs[jobs["status"] == "delivered"]
    if delivered["actual_delivery_date"].isna().any():
        problems.append("jobs: delivered job missing actual_delivery_date")
    return problems


def validate_all(tables: dict[str, pd.DataFrame]) -> list[str]:
    problems: list[str] = []
    for name, df in tables.items():
        problems += check_required_columns(name, df)
    problems += check_unique_ids("drivers", tables["drivers"], "driver_id")
    problems += check_unique_ids("vehicles", tables["vehicles"], "vehicle_id")
    problems += check_unique_ids("jobs", tables["jobs"], "job_id")
    problems += check_jobs(tables["jobs"])
    return problems


def main() -> None:
    tables = {name: pd.read_csv(PROCESSED_DIR / f"{name}.csv")
              for name in REQUIRED_COLUMNS}
    problems = validate_all(tables)
    if problems:
        print("Validation FAILED:")
        for p in problems:
            print(f"  - {p}")
        raise SystemExit(1)
    print("All validation checks passed.")


if __name__ == "__main__":
    main()

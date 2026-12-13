"""Load the processed CSVs into the SQLite database.

Rebuilds the database from scratch each run: applies sql/schema.sql,
sql/indexes.sql and sql/views.sql, then inserts data/processed/*.csv.
The resulting database can be queried with sql/analysis_queries.sql
or connected to Power BI / any SQL client.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from database import connect, db_path, initialise

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Insert order respects foreign keys; only schema columns are loaded
# (derived metrics such as delay_days live in the views instead).
TABLE_COLUMNS = {
    "depots": ["depot_code", "city", "state"],
    "drivers": ["driver_id", "driver_name", "home_depot", "licence_class", "start_date"],
    "vehicles": ["vehicle_id", "rego", "home_depot", "vehicle_type", "capacity_kg"],
    "jobs": ["job_id", "origin_depot", "destination_depot", "driver_id",
             "vehicle_id", "freight_type", "weight_kg", "distance_km",
             "pickup_date", "planned_delivery_date", "actual_delivery_date", "status"],
}


def load_all() -> Path:
    path = db_path()
    if path.exists():
        path.unlink()  # rebuild from scratch for reproducibility
    conn = connect(path)
    try:
        initialise(conn)
        for table, columns in TABLE_COLUMNS.items():
            df = pd.read_csv(PROCESSED_DIR / f"{table}.csv")
            df[columns].to_sql(table, conn, if_exists="append", index=False)
            print(f"Loaded {len(df):>5} rows -> {table}")
        conn.commit()
    finally:
        conn.close()
    return path


def main() -> None:
    path = load_all()
    print(f"Database ready: {path}")


if __name__ == "__main__":
    main()

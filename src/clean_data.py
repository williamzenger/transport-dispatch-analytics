"""Clean the raw dispatch data into analysis-ready tables.

Reads CSVs from data/raw/, applies standard cleaning steps and writes
the results to data/processed/:
    - parse date columns to datetime
    - drop exact duplicate rows
    - standardise text fields (strip whitespace, consistent casing)
    - add derived columns: transit_days, delay_days, on_time flag
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

DATE_COLUMNS = {
    "drivers": ["start_date"],
    "jobs": ["pickup_date", "planned_delivery_date", "actual_delivery_date"],
}


def clean_table(name: str, df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates().copy()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()
    for col in DATE_COLUMNS.get(name, []):
        df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def add_job_metrics(jobs: pd.DataFrame) -> pd.DataFrame:
    jobs = jobs.copy()
    jobs["transit_days"] = (jobs["actual_delivery_date"] - jobs["pickup_date"]).dt.days
    jobs["delay_days"] = (jobs["actual_delivery_date"] - jobs["planned_delivery_date"]).dt.days
    jobs["on_time"] = jobs["delay_days"].le(0).astype("boolean")
    not_delivered = jobs["status"] != "delivered"
    jobs.loc[not_delivered, ["transit_days", "delay_days"]] = pd.NA
    jobs.loc[not_delivered, "on_time"] = pd.NA
    return jobs


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    for name in ["depots", "drivers", "vehicles", "jobs"]:
        df = pd.read_csv(RAW_DIR / f"{name}.csv")
        df = clean_table(name, df)
        if name == "jobs":
            df = add_job_metrics(df)
        path = PROCESSED_DIR / f"{name}.csv"
        df.to_csv(path, index=False)
        print(f"Wrote {len(df):>5} rows -> {path}")


if __name__ == "__main__":
    main()

"""Tests for the cleaning step in src/clean_data.py."""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from clean_data import add_job_metrics, clean_table


def raw_jobs() -> pd.DataFrame:
    return pd.DataFrame({
        "job_id": [1, 2, 3],
        "status": [" delivered ", "delivered", "in_transit"],
        "pickup_date": ["2026-01-05", "2026-01-05", "2026-01-06"],
        "planned_delivery_date": ["2026-01-07", "2026-01-07", "2026-01-09"],
        "actual_delivery_date": ["2026-01-07", "2026-01-09", None],
    })


def test_clean_table_strips_text_and_parses_dates():
    cleaned = clean_table("jobs", raw_jobs())
    assert cleaned.loc[0, "status"] == "delivered"
    assert pd.api.types.is_datetime64_any_dtype(cleaned["pickup_date"])


def test_clean_table_drops_exact_duplicates():
    df = pd.concat([raw_jobs(), raw_jobs().iloc[[0]]], ignore_index=True)
    assert len(clean_table("jobs", df)) == 3


def test_add_job_metrics_delay_and_on_time():
    jobs = add_job_metrics(clean_table("jobs", raw_jobs()))
    assert jobs.loc[0, "delay_days"] == 0
    assert bool(jobs.loc[0, "on_time"]) is True
    assert jobs.loc[1, "delay_days"] == 2
    assert bool(jobs.loc[1, "on_time"]) is False
    # In-transit jobs have no delivery metrics yet.
    assert pd.isna(jobs.loc[2, "delay_days"])

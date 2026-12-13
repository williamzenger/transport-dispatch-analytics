"""Tests for the data-validation rules in src/validate_data.py."""

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from validate_data import check_jobs, check_required_columns, check_unique_ids


@pytest.fixture
def valid_jobs() -> pd.DataFrame:
    return pd.DataFrame({
        "job_id": [1, 2],
        "origin_depot": ["BNE", "SYD"],
        "destination_depot": ["SYD", "MEL"],
        "driver_id": [1, 2],
        "vehicle_id": [1, 2],
        "weight_kg": [5000, 12000],
        "distance_km": [920, 880],
        "pickup_date": ["2026-01-05", "2026-01-06"],
        "actual_delivery_date": ["2026-01-07", "2026-01-08"],
        "status": ["delivered", "delivered"],
    })


def test_valid_jobs_pass(valid_jobs):
    assert check_jobs(valid_jobs) == []


def test_negative_weight_is_flagged(valid_jobs):
    valid_jobs.loc[0, "weight_kg"] = -100
    assert any("weight" in p for p in check_jobs(valid_jobs))


def test_unknown_status_is_flagged(valid_jobs):
    valid_jobs.loc[0, "status"] = "lost"
    assert any("status" in p for p in check_jobs(valid_jobs))


def test_delivered_job_needs_delivery_date(valid_jobs):
    valid_jobs.loc[0, "actual_delivery_date"] = None
    assert any("actual_delivery_date" in p for p in check_jobs(valid_jobs))


def test_missing_column_is_flagged(valid_jobs):
    assert check_required_columns("jobs", valid_jobs.drop(columns=["status"]))


def test_duplicate_ids_are_flagged(valid_jobs):
    valid_jobs.loc[1, "job_id"] = 1
    assert check_unique_ids("jobs", valid_jobs, "job_id")

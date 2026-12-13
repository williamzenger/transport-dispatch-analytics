"""Tests for the synthetic data generator in src/generate_data.py."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import generate_data as gen


def test_depots_cover_six_cities():
    depots = gen.build_depots()
    assert len(depots) == 6
    assert depots["depot_code"].is_unique


def test_drivers_and_vehicles_per_depot():
    drivers = gen.build_drivers(n_per_depot=5)
    vehicles = gen.build_vehicles(n_per_depot=4)
    assert len(drivers) == 30
    assert len(vehicles) == 24
    assert set(drivers["licence_class"]) <= {"HR", "HC", "MC"}


def test_jobs_are_reproducible_with_seed():
    random.seed(42)
    drivers, vehicles = gen.build_drivers(), gen.build_vehicles()
    jobs_a = gen.build_jobs(drivers, vehicles, n_jobs=50)
    random.seed(42)
    drivers, vehicles = gen.build_drivers(), gen.build_vehicles()
    jobs_b = gen.build_jobs(drivers, vehicles, n_jobs=50)
    assert jobs_a.equals(jobs_b)


def test_job_dates_are_consistent():
    random.seed(1)
    jobs = gen.build_jobs(gen.build_drivers(), gen.build_vehicles(), n_jobs=200)
    assert (jobs["planned_delivery_date"] >= jobs["pickup_date"]).all()
    delivered = jobs[jobs["status"] == "delivered"]
    assert delivered["actual_delivery_date"].notna().all()
    assert (delivered["actual_delivery_date"] >= delivered["pickup_date"]).all()


def test_config_defaults_load():
    config = gen.load_config()
    assert config["seed"] == 42
    assert config["n_jobs"] > 0

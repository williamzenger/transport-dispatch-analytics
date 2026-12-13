"""Tests for the business rules in config/business_rules.yaml.

The rule functions live in src/validate_data.py and mirror the YAML
definitions; these tests pin the agreed thresholds so a silent change
to either side is caught.
"""

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from validate_data import delay_category, is_on_time

RULES_PATH = Path(__file__).resolve().parent.parent / "config" / "business_rules.yaml"


def test_on_time_boundary():
    assert is_on_time(-1) is True   # early
    assert is_on_time(0) is True    # exactly on the planned date
    assert is_on_time(1) is False   # one day late


def test_delay_categories():
    assert delay_category(0) == "on_time"
    assert delay_category(1) == "minor_delay"
    assert delay_category(2) == "major_delay"
    assert delay_category(5) == "major_delay"


def test_yaml_rules_match_code_thresholds():
    rules = yaml.safe_load(RULES_PATH.read_text(encoding="utf-8"))
    assert rules["on_time"]["max_delay_days"] == 0
    assert rules["delay_categories"]["major_delay"] == 2
    assert rules["kpi_targets"]["on_time_pct"] == 95.0
    assert set(rules["validation"]["valid_statuses"]) == {
        "delivered", "in_transit", "cancelled"}

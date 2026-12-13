"""Run the full pipeline end to end.

Stages:
    1. generate_data  - synthetic CSVs into data/raw/
    2. clean_data     - cleaned CSVs into data/processed/
    3. validate_data  - data-quality gate (fails the run on problems)
    4. load_data      - load processed data into the SQLite database

Usage: python src/run_pipeline.py
"""

from __future__ import annotations

import clean_data
import generate_data
import load_data
import validate_data


def main() -> None:
    print("== 1/4 Generate synthetic data ==")
    generate_data.main()
    print("\n== 2/4 Clean data ==")
    clean_data.main()
    print("\n== 3/4 Validate data ==")
    validate_data.main()
    print("\n== 4/4 Load into database ==")
    load_data.main()
    print("\nPipeline complete.")


if __name__ == "__main__":
    main()

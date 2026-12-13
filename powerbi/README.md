# Power BI Dashboard

Planned deliverable: `transport_dashboard.pbix`, built in Power BI Desktop on
top of `data/processed/` (or the SQLite database from `src/load_data.py`).

A `.pbix` file can only be created in Power BI Desktop, so it is not part of
this scaffold yet. When building it:

1. Import `jobs`, `drivers`, `vehicles`, `depots` from `data/processed/`.
2. Model as a star schema (see `data_model.png` and `../docs/erd.md`).
3. Add the measures from `dax_measures.md`.
4. Pages: Network overview (KPI cards + monthly trend), Depot performance,
   Lane analysis, Delay analysis.
5. Save screenshots into `dashboard_screenshots/` and commit the `.pbix` here.

"""Database helpers: connect to SQLite and apply the SQL schema."""

from __future__ import annotations

import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = BASE_DIR / "data" / "transport.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"
INDEXES_PATH = BASE_DIR / "sql" / "indexes.sql"
VIEWS_PATH = BASE_DIR / "sql" / "views.sql"


def db_path() -> Path:
    """Resolve the SQLite path from DATABASE_URL or the default location."""
    url = os.environ.get("DATABASE_URL", "")
    if url.startswith("sqlite:///"):
        path = Path(url.removeprefix("sqlite:///"))
        return path if path.is_absolute() else BASE_DIR / path
    return DEFAULT_DB_PATH


def connect(path: Path | None = None) -> sqlite3.Connection:
    path = path or db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _run_script(conn: sqlite3.Connection, script: Path) -> None:
    conn.executescript(script.read_text(encoding="utf-8"))


def initialise(conn: sqlite3.Connection) -> None:
    """Create tables, indexes and views (safe to re-run on a fresh DB)."""
    _run_script(conn, SCHEMA_PATH)
    _run_script(conn, INDEXES_PATH)
    _run_script(conn, VIEWS_PATH)
    conn.commit()

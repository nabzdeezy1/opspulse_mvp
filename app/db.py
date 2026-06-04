import json
import sqlite3
from pathlib import Path
from typing import List, Optional

from app.models import Pipeline

DATA_DIR = Path(__file__).resolve().parent / "data"
DB_PATH = DATA_DIR / "opspulse.db"
SEED_PATH = DATA_DIR / "seed_pipelines.json"


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialise_database() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with get_connection() as connection:
        connection.execute(
            '''
            CREATE TABLE IF NOT EXISTS pipelines (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                owner TEXT NOT NULL,
                status TEXT NOT NULL,
                last_run TEXT NOT NULL,
                row_count INTEGER NOT NULL,
                expected_row_count INTEGER NOT NULL,
                failed_checks INTEGER NOT NULL,
                recent_change TEXT NOT NULL,
                notes TEXT NOT NULL
            )
            '''
        )

        existing_count = connection.execute("SELECT COUNT(*) FROM pipelines").fetchone()[0]
        if existing_count == 0:
            seed_data = json.loads(SEED_PATH.read_text(encoding="utf-8"))
            for item in seed_data["pipelines"]:
                connection.execute(
                    '''
                    INSERT INTO pipelines (
                        id, name, owner, status, last_run, row_count,
                        expected_row_count, failed_checks, recent_change, notes
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''',
                    (
                        item["id"],
                        item["name"],
                        item["owner"],
                        item["status"],
                        item["last_run"],
                        item["row_count"],
                        item["expected_row_count"],
                        item["failed_checks"],
                        item["recent_change"],
                        item["notes"],
                    ),
                )


def _row_to_pipeline(row: sqlite3.Row) -> Pipeline:
    return Pipeline(
        id=row["id"],
        name=row["name"],
        owner=row["owner"],
        status=row["status"],
        last_run=row["last_run"],
        row_count=row["row_count"],
        expected_row_count=row["expected_row_count"],
        failed_checks=row["failed_checks"],
        recent_change=row["recent_change"],
        notes=row["notes"],
    )


def list_pipelines() -> List[Pipeline]:
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM pipelines ORDER BY name").fetchall()
    return [_row_to_pipeline(row) for row in rows]


def get_pipeline(pipeline_id: str) -> Optional[Pipeline]:
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM pipelines WHERE id = ?",
            (pipeline_id,),
        ).fetchone()

    if row is None:
        return None

    return _row_to_pipeline(row)

import os

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, Query
from psycopg.rows import dict_row
from pathlib import Path
from backend.rules import assess
from fastapi.responses import FileResponse
load_dotenv()
app = FastAPI(title="IAMP API")

LATEST_SQL = """
SELECT DISTINCT ON (machine_id, signal)
    machine_id, signal, value, unit, recorded_at
FROM readings
ORDER BY machine_id, signal, recorded_at DESC
"""

HISTORY_SQL = """
SELECT signal, value, unit, recorded_at
FROM readings
WHERE machine_id = %s
ORDER BY recorded_at DESC
LIMIT %s
"""


def query(sql: str, params: tuple = ()) -> list[dict]:
    with psycopg.connect(
        host="127.0.0.1",
        port=5432,
        dbname="iamp",
        user="iamp",
        password=os.environ["POSTGRES_PASSWORD"],
        row_factory=dict_row,
    ) as database:
        return database.execute(sql, params).fetchall()
DASHBOARD = Path(__file__).resolve().parents[1] / "applications" / "dashboard" / "index.html"


@app.get("/")
def dashboard():
    return FileResponse(DASHBOARD)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/machines")
def machines():
    rows = query(LATEST_SQL)
    for row in rows:
        row["status"], row["reason"] = assess(row["signal"], row["value"])
    return rows


@app.get("/machines/{machine_id}/readings")
def readings(machine_id: str, limit: int = Query(50, ge=1, le=500)):
    return query(HISTORY_SQL, (machine_id, limit))

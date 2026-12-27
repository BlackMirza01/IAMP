# IAMP

Industrial Autonomous Manufacturing Platform: a simulated factory line that streams
machine data, stores it and raises alarms on a live web dashboard.

Status: version 0.1 in development.

## What works today

- Simulator for one line of three machines, with fault injection
- Readings sent over MQTT and stored in PostgreSQL
- FastAPI backend with warning and critical temperature rules
- Dashboard that refreshes every second

Planned: approving a proposed fix and verifying that the machine recovers.

## Architecture

    simulator -> MQTT (Mosquitto) -> ingest -> PostgreSQL -> API -> dashboard

## Run it (Windows PowerShell)

You need Python 3.12 and Docker Desktop.

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env    # then set POSTGRES_PASSWORD
    docker compose up -d

Then run each of these in its own terminal, with the virtual environment active:

    python -m backend.ingest
    uvicorn backend.api:app
    python -m simulation.publisher

Open http://127.0.0.1:8000. To make machine M2 overheat, start the simulator with
`python -m simulation.publisher M2`.

## Tests

    pip install -r requirements-dev.txt
    python -m pytest -v

The MQTT broker allows anonymous access and listens only on this computer. It is a
development setup, not a production one.

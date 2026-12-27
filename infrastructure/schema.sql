CREATE TABLE IF NOT EXISTS readings (
    message_id  UUID PRIMARY KEY,
    machine_id  TEXT NOT NULL,
    signal      TEXT NOT NULL,
    value       DOUBLE PRECISION NOT NULL,
    unit        TEXT NOT NULL,
    recorded_at TIMESTAMPTZ NOT NULL
);

CREATE INDEX IF NOT EXISTS readings_machine_time
    ON readings (machine_id, recorded_at);
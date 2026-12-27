import os
import sys
from pathlib import Path

import paho.mqtt.client as mqtt
import psycopg
from dotenv import load_dotenv

# `python backend/ingest.py` puts this folder on sys.path, not the project root.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from contracts.messages import Reading

INSERT_SQL = """
INSERT INTO readings (message_id, machine_id, signal, value, unit, recorded_at)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (message_id) DO NOTHING
"""


def to_row(reading: Reading) -> tuple:
    return (
        reading.message_id,
        reading.machine_id,
        reading.signal,
        reading.value,
        reading.unit,
        reading.timestamp,
    )


def main() -> None:
    load_dotenv()
    database = psycopg.connect(
        host="127.0.0.1",
        port=5432,
        dbname="iamp",
        user="iamp",
        password=os.environ["POSTGRES_PASSWORD"],
        autocommit=True,
    )

    def on_connect(client, userdata, flags, reason_code, properties):
        client.subscribe("factory/#")

    def on_message(client, userdata, message):
        try:
            reading = Reading.from_json(message.payload.decode())
            database.execute(INSERT_SQL, to_row(reading))
            print("saved", reading.machine_id, reading.value)
        except (ValueError, TypeError, psycopg.DataError) as error:
            print("rejected", message.topic, error)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect("127.0.0.1", 1883)

    try:
        client.loop_forever()
    except KeyboardInterrupt:
        print("stopping")
    finally:
        client.disconnect()
        database.close()


if __name__ == "__main__":
    main()

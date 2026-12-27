import sys
import time
from pathlib import Path

import paho.mqtt.client as mqtt

# `python simulation/publisher.py` puts this folder on sys.path, not the project root.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from simulation.line import ProductionLine
from simulation.machine import State


def topic_for(line_id: str, machine_id: str, signal: str) -> str:
    return f"factory/{line_id}/{machine_id}/{signal}"


def main() -> None:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect("127.0.0.1", 1883)
    client.loop_start()
    line = ProductionLine("L1", size=3, seed=42)
    for machine in line.machines:
        if machine.machine_id in sys.argv[1:]:
            machine.state = State.FAULT

    try:
        while True:
            for reading in line.tick():
                topic = topic_for(line.line_id, reading.machine_id, reading.signal)
                client.publish(topic, reading.to_json())
                print(topic, reading.value)
            time.sleep(1)
    except KeyboardInterrupt:
        print("stopping")
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()

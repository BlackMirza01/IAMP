import random
import sys
from pathlib import Path

# `python simulation/line.py` puts this folder on sys.path, not the project root.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from contracts.messages import Reading
from simulation.machine import Machine


class ProductionLine:
    def __init__(self, line_id: str, size: int, seed: int) -> None:
        self.line_id = line_id
        self.machines = [
            Machine(f"M{n}", random.Random(seed + n))
            for n in range(1, size + 1)
        ]

    def tick(self) -> list[Reading]:
        readings = []
        for machine in self.machines:
            machine.tick()
            value = round(machine.temperature, 2)
            readings.append(
                Reading(machine.machine_id, "temperature", value, "C")
            )
        return readings


if __name__ == "__main__":
    line = ProductionLine("L1", size=3, seed=42)
    for _ in range(3):
        for reading in line.tick():
            print(reading.to_json())
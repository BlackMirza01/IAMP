import random
from dataclasses import dataclass
from enum import Enum


class State(Enum):
    IDLE = "idle"
    RUNNING = "running"
    FAULT = "fault"
    STOPPED = "stopped"


@dataclass
class Machine:
    machine_id: str
    rng: random.Random
    state: State = State.RUNNING
    temperature: float = 20.0

    def tick(self) -> None:
        """Advance the simulation by one second."""
        target =         targets = {State.RUNNING: 60.0, State.FAULT: 95.0}
        target = targets.get(self.state, 20.0)
        self.temperature += (target - self.temperature) * 0.1
        self.temperature += self.rng.uniform(-0.5, 0.5)


if __name__ == "__main__":
    machine = Machine("M1", random.Random(42))
    for second in range(10):
        machine.tick()
        print(second, machine.state.value, round(machine.temperature, 1))
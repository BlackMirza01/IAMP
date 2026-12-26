import random

from simulation.machine import Machine, State


def run(state: State, seconds: int) -> float:
    machine = Machine("M1", random.Random(42), state=state)
    for _ in range(seconds):
        machine.tick()
    return machine.temperature


def test_same_seed_gives_same_result():
    assert run(State.RUNNING, 10) == run(State.RUNNING, 10)


def test_running_machine_heats_up():
    assert run(State.RUNNING, 60) > 50


def test_stopped_machine_stays_near_room_temperature():
    assert 15 <= run(State.STOPPED, 60) <= 25
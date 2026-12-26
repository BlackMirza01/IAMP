from simulation.line import ProductionLine

def values()-> list[float]:
    line=ProductionLine("L1", size=3 , seed=42)
    return [reading.value for reading in line. tick()]


def test_line_reports_every_machine():
    line = ProductionLine("L1", size=3 , seed=42)
    ids = [reading.machine_id for reading in line.tick()]
    assert ids == [ "M1", "M2", "M3"]

def  test_same_seed_gives_same_values():

    assert values() == values()

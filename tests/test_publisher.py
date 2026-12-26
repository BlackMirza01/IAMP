from simulation.publisher import topic_for


def test_topic_names_line_machine_and_signal():
    assert topic_for("L1", "M2", "temperature") == "factory/L1/M2/temperature"
     

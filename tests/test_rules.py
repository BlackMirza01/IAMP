from backend.rules import assess


def test_normal_temperature_is_ok():
    assert assess("temperature", 60.0) == ("ok", "")


def test_high_temperature_is_a_warning():
    assert assess("temperature", 80.0)[0] == "warning"


def test_very_high_temperature_is_critical():
    assert assess("temperature", 90.0)[0] == "critical"

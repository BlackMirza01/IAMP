from contracts.messages import Reading


def test_reading_survives_json_round_trip():
    original = Reading("M1", "temperature", 41.5, "C")
    assert Reading.from_json(original.to_json()) == original


def test_each_reading_has_its_own_id():
    first = Reading("M1", "temperature", 41.5, "C")
    second = Reading("M1", "temperature", 41.5, "C")
    assert first.message_id != second.message_id
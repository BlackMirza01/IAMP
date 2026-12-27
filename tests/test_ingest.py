from backend.ingest import to_row
from contracts.messages import Reading


def test_row_matches_column_order():
    reading = Reading("M1", "temperature", 41.5, "C")
    row = to_row(reading)
    assert row[0] == reading.message_id
    assert row[1:5] == ("M1", "temperature", 41.5, "C")
    assert row[5] == reading.timestamp
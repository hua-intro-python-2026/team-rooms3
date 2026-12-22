from app.storage import load_records


def test_normal_file(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text(
        "room,day,start,end\n"
        "A12,Mon,10,12\n"
        "B12,Tue,9,11\n",
        encoding="utf-8",
    )
    assert load_records(data) == [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
    ]


def test_header_only_returns_empty_list(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("room,day,start,end\n", encoding="utf-8")
    assert load_records(data) == []


def test_bad_row_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text(
        "room,day,start,end\n"
        "A12,Mon,10,12\n"
        "B12,Tue,nine,11\n",
        encoding="utf-8",
    )
    assert load_records(data) == [{"room": "A12", "day": "Mon", "start": 10, "end": 12}]


def test_empty_number_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text(
        "room,day,start,end\n"
        "A12,Mon,10,12\n"
        "B12,Tue,,11\n",
        encoding="utf-8",
    )
    assert load_records(data) == [{"room": "A12", "day": "Mon", "start": 10, "end": 12}]


def test_room_that_looks_numeric_stays_a_string(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text(
        "room,day,start,end\n"
        "12,Mon,10,12\n",
        encoding="utf-8",
    )
    assert load_records(data) == [{"room": "12", "day": "Mon", "start": 10, "end": 12}]

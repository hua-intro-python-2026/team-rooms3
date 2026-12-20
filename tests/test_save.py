from app.storage import save_records


def test_save_records_normal(tmp_path):
    output = tmp_path / "records.csv"
    records = [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
    ]

    count = save_records(records, output)

    assert count == 2
    assert output.read_text(encoding="utf-8").splitlines() == [
        "room,day,start,end",
        "A12,Mon,10,12",
        "B12,Tue,9,11",
    ]


def test_save_records_empty_list(tmp_path):
    output = tmp_path / "empty.csv"

    count = save_records([], output)

    assert count == 0
    assert output.read_text(encoding="utf-8").splitlines() == [
        "room,day,start,end",
    ]


def test_save_records_overwrites_existing_file(tmp_path):
    output = tmp_path / "records.csv"
    output.write_text("room,day,start,end\nOLD,Fri,8,9\n", encoding="utf-8")
    records = [
        {"room": "B13", "day": "Wed", "start": 10, "end": 14},
    ]

    count = save_records(records, output)

    assert count == 1
    assert output.read_text(encoding="utf-8").splitlines() == [
        "room,day,start,end",
        "B13,Wed,10,14",
    ]
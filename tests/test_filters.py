from app.filters import bookings_for


def test_bookings_for_room():
    bookings = [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
        {"room": "A12", "day": "Mon", "start": 12, "end": 14},
    ]

    assert bookings_for(bookings, "A12") == [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "A12", "day": "Mon", "start": 12, "end": 14},
    ]


def test_bookings_for_unknown_room():
    bookings = [
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
    ]

    assert bookings_for(bookings, "A12") == []


def test_bookings_for_empty_list():
    assert bookings_for([], "A12") == []
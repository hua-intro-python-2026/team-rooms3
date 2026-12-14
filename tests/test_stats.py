from app.stats import is_free


def test_is_free_normal():
    bookings = [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "A12", "day": "Mon", "start": 14, "end": 16},
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
    ]

    # A12 Mon 17-19: nothing booked then, free
    assert is_free(bookings, "A12", "Mon", 17, 19) is True
    # A12 Mon 11-13: overlaps 10-12, not free
    assert is_free(bookings, "A12", "Mon", 11, 13) is False


def test_is_free_border():
    bookings = [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "A12", "day": "Mon", "start": 14, "end": 16},
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
    ]

    # A12 Mon 12-14: touches 10-12 and 14-16, free 
    assert is_free(bookings, "A12", "Mon", 12, 14) is True
    # B12 Tue 11-12: touches 9-11, free
    assert is_free(bookings, "B12", "Tue", 11, 12) is True
    # A12 Mon 10-12: exactly the same slot, not free
    assert is_free(bookings, "A12", "Mon", 10, 12) is False


def test_is_free_odd_input():
    bookings = [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "A12", "day": "Mon", "start": 14, "end": 16},
        {"room": "B12", "day": "Tue", "start": 9, "end": 11},
    ]

    # A12 Mon 9-13: covers all of 10-12, not free
    assert is_free(bookings, "A12", "Mon", 9, 13) is False
    # A12 Mon 10-11: inside 10-12, not free
    assert is_free(bookings, "A12", "Mon", 10, 11) is False
    # B12 Tue 10-11: inside 9-11, not free
    assert is_free(bookings, "B12", "Tue", 10, 11) is False
    # A12 Wed 10-12: no bookings on Wed, free
    assert is_free(bookings, "A12", "Wed", 10, 12) is True
    # empty list [], A12 Mon 10-12: nothing booked, free
    assert is_free([], "A12", "Mon", 10, 12) is True
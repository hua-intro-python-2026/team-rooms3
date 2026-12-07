from app.costs import booking_hours


def test_booking_hours_normal():
    assert booking_hours(10, 12) == 2


def test_booking_hours_border():
    assert booking_hours(8, 20) == 12  # full day (min to max)
    assert booking_hours(8, 9) == 1    # minimum duration at opening


def test_booking_hours_odd_input():
    assert booking_hours(12, 12) == 0  # 0 hours
    assert booking_hours(14, 10) == 0  # reversed
    assert booking_hours(7, 10) == 0   # out of range (before 8)
    assert booking_hours(18, 21) == 0  # out of range (after 20)
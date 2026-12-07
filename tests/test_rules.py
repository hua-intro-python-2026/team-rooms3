from app.rules import is_valid_hour


def test_is_valid_hour_normal():
    assert is_valid_hour(12) is True


def test_is_valid_hour_border():
    assert is_valid_hour(8) is True
    assert is_valid_hour(20) is True


def test_is_valid_hour_odd_input():
    assert is_valid_hour(7) is False
    assert is_valid_hour(21) is False

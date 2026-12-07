def is_valid_hour(hour):
    """Return True if hour is between 8 and 20 inclusive.

    Valid hours are the opening and closing hours of the campus.
    Returns False for hours outside this range.
    """
    if hour < 8 or hour > 20:
        return False

    return True

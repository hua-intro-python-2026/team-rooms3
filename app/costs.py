def booking_hours(start, end):
    """Calculate the duration of a booking in whole hours.

    Rules:
        - Both start and end must be valid hours (8 to 20 inclusive).
        - end must be greater than start.
        - Returns 0 if start or end is invalid, or if end <= start.
    """
    if start < 8 or start > 20:
        return 0
    if end < 8 or end > 20:
        return 0
    if end <= start:
        return 0
    return end - start

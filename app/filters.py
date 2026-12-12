def bookings_for(bookings, room):
    """Return a new list with the bookings for room, in the same order."""
    result = []

    for booking in bookings:
        if booking["room"] == room:
            result.append(booking)

    return result
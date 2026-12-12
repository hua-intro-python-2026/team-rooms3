def is_free(bookings, room, day, start, end):
    """
    Check if a room is free for a given time slot on a specific day.

    bookings: List of existing bookings, each represented as a dictionary with keys 'room', 'day', 'start', and 'end'.
    room: The room to check availability for.
    day: The day to check availability on.
    start: The start time of the desired booking (in 24-hour format).
    end: The end time of the desired booking (in 24-hour format).
    return: True if the room is free, False otherwise.
    """
    for booking in bookings:
        if booking['room'] == room and booking['day'] == day:
            # The below condition checks if the desired time slot overlaps with an existing booking.
            if not (end <= booking['start'] or start >= booking['end']):
                return False
    return True
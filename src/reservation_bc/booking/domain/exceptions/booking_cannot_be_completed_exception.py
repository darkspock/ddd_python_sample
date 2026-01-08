class BookingCannotBeCompletedException(Exception):
    """Raised when a booking cannot be completed from its current state."""

    def __init__(self, booking_id: str, current_status: str):
        self.booking_id = booking_id
        self.current_status = current_status
        super().__init__(
            f"Booking '{booking_id}' cannot be completed. "
            f"Current status: {current_status}"
        )

class BookingNotFoundException(Exception):
    """Raised when a booking cannot be found by ID."""

    def __init__(self, booking_id: str):
        self.booking_id = booking_id
        super().__init__(f"Booking with id '{booking_id}' not found")

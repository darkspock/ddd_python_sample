from src.shared.domain.exceptions import DomainException


class BookingInPastException(DomainException):
    """Raised when trying to create a booking in the past."""

    def __init__(self, date: str, time: str):
        super().__init__(
            f"Cannot create booking for {date} at {time}: date is in the past"
        )
        self.date = date
        self.time = time

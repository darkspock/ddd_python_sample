from src.shared.domain.exceptions import DomainException


class BookingOutsideHoursException(DomainException):
    """Raised when trying to create a booking outside restaurant hours."""

    OPENING_HOUR = 12
    CLOSING_HOUR = 22

    def __init__(self, time: str):
        super().__init__(
            f"Cannot create booking at {time}: restaurant is only open "
            f"from {self.OPENING_HOUR}:00 to {self.CLOSING_HOUR}:00"
        )
        self.time = time

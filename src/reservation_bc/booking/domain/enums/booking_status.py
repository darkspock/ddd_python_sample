from enum import Enum


class BookingStatus(str, Enum):
    """Status of a restaurant booking.

    Inherits from str for JSON serialization compatibility.
    """
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    NO_SHOW = "no_show"

    @classmethod
    def default(cls) -> "BookingStatus":
        """Return the default status for new bookings."""
        return cls.PENDING

    def can_confirm(self) -> bool:
        """Check if booking can be confirmed from this status."""
        return self == BookingStatus.PENDING

    def can_cancel(self) -> bool:
        """Check if booking can be cancelled from this status."""
        return self in (BookingStatus.PENDING, BookingStatus.CONFIRMED)

    def can_complete(self) -> bool:
        """Check if booking can be completed from this status."""
        return self == BookingStatus.CONFIRMED

    def can_mark_no_show(self) -> bool:
        """Check if booking can be marked as no-show from this status."""
        return self == BookingStatus.CONFIRMED

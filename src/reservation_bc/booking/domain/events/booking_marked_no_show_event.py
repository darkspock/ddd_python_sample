from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from src.shared.domain import DomainEvent

if TYPE_CHECKING:
    from ..entities.booking import Booking


@dataclass(frozen=True, kw_only=True)
class BookingMarkedNoShowEvent(DomainEvent):
    """Event raised when a booking is marked as no-show."""
    booking_id: str
    marked_at: datetime

    def get_name(self) -> str:
        return "booking.marked_no_show"

    @classmethod
    def from_entity(cls, booking: "Booking") -> "BookingMarkedNoShowEvent":
        """Create event from Booking entity."""
        return cls(
            booking_id=booking.id.value,
            marked_at=booking.no_show_at or datetime.utcnow()
        )

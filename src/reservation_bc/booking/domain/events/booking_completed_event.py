from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from src.shared.domain import DomainEvent

if TYPE_CHECKING:
    from ..entities.booking import Booking


@dataclass(frozen=True, kw_only=True)
class BookingCompletedEvent(DomainEvent):
    """Event raised when a booking is completed."""
    booking_id: str
    completed_at: datetime

    def get_name(self) -> str:
        return "booking.completed"

    @classmethod
    def from_entity(cls, booking: "Booking") -> "BookingCompletedEvent":
        """Create event from Booking entity."""
        return cls(
            booking_id=booking.id.value,
            completed_at=booking.completed_at or datetime.utcnow()
        )

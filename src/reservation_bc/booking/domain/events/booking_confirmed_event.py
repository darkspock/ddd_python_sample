from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from src.shared.domain import DomainEvent

if TYPE_CHECKING:
    from ..entities.booking import Booking


@dataclass(frozen=True, kw_only=True)
class BookingConfirmedEvent(DomainEvent):
    """Event raised when a booking is confirmed."""
    booking_id: str
    confirmed_at: datetime

    def get_name(self) -> str:
        return "booking.confirmed"

    @classmethod
    def from_entity(cls, booking: "Booking") -> "BookingConfirmedEvent":
        """Create event from Booking entity."""
        return cls(
            booking_id=booking.id.value,
            confirmed_at=booking.confirmed_at or datetime.utcnow()
        )

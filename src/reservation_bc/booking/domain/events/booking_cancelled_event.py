from dataclasses import dataclass
from datetime import datetime
from typing import Optional, TYPE_CHECKING

from src.shared.domain import DomainEvent

if TYPE_CHECKING:
    from ..entities.booking import Booking


@dataclass(frozen=True, kw_only=True)
class BookingCancelledEvent(DomainEvent):
    """Event raised when a booking is cancelled."""
    booking_id: str
    reason: Optional[str]
    cancelled_at: datetime

    def get_name(self) -> str:
        return "booking.cancelled"

    @classmethod
    def from_entity(cls, booking: "Booking") -> "BookingCancelledEvent":
        """Create event from Booking entity."""
        return cls(
            booking_id=booking.id.value,
            reason=booking.cancellation_reason,
            cancelled_at=booking.cancelled_at or datetime.utcnow()
        )

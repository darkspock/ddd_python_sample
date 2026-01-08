from dataclasses import dataclass
from typing import TYPE_CHECKING

from src.shared.domain import DomainEvent

if TYPE_CHECKING:
    from ..entities.booking import Booking


@dataclass(frozen=True, kw_only=True)
class BookingCreatedEvent(DomainEvent):
    """Event raised when a new booking is created."""
    booking_id: str
    client_id: str
    restaurant_id: str
    date: str
    time: str
    party_size: int
    status: str

    def get_name(self) -> str:
        return "booking.created"

    @classmethod
    def from_entity(cls, booking: "Booking") -> "BookingCreatedEvent":
        """Create event from Booking entity."""
        return cls(
            booking_id=booking.id.value,
            client_id=booking.client_id.value,
            restaurant_id=booking.restaurant_id.value,
            date=booking.time_slot.date_string(),
            time=booking.time_slot.time_string(),
            party_size=booking.party_size.value,
            status=booking.status.value
        )

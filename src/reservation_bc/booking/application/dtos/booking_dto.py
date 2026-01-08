from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List, TYPE_CHECKING

from .booking_product_dto import BookingProductDto

if TYPE_CHECKING:
    from ...domain.entities import Booking


@dataclass
class BookingDto:
    """Data Transfer Object for Booking entity."""
    id: str
    client_id: str
    restaurant_id: str
    date: str
    time: str
    party_size: int
    status: str
    special_requests: Optional[str]
    confirmed_at: Optional[datetime]
    cancelled_at: Optional[datetime]
    cancellation_reason: Optional[str]
    completed_at: Optional[datetime]
    no_show_at: Optional[datetime]
    products: List[BookingProductDto]
    total_price_cents: int
    created_at: datetime

    @classmethod
    def from_entity(cls, entity: "Booking") -> "BookingDto":
        """Create DTO from Booking entity."""
        return cls(
            id=entity.id.value,
            client_id=entity.client_id.value,
            restaurant_id=entity.restaurant_id.value,
            date=entity.time_slot.date_string(),
            time=entity.time_slot.time_string(),
            party_size=entity.party_size.value,
            status=entity.status.value,
            special_requests=entity.special_requests,
            confirmed_at=entity.confirmed_at,
            cancelled_at=entity.cancelled_at,
            cancellation_reason=entity.cancellation_reason,
            completed_at=entity.completed_at,
            no_show_at=entity.no_show_at,
            products=[
                BookingProductDto.from_entity(p) for p in entity.products
            ],
            total_price_cents=entity.get_total_price().amount_cents,
            created_at=entity.created_at
        )

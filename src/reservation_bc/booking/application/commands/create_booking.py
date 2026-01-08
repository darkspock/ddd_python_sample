from dataclasses import dataclass
from typing import Optional, List

from ...domain.entities import Booking
from ...domain.value_objects import (
    BookingId, ClientId, RestaurantId, PartySize, TimeSlot
)
from ...domain.enums import ProductType
from ...domain.interfaces import BookingRepositoryInterface
from src.shared.application.interfaces import EventBusInterface


@dataclass(frozen=True)
class ProductInput:
    """Input data for a booking product."""
    product_type: str
    quantity: int


@dataclass(frozen=True)
class CreateBookingCommand:
    """Command to create a new booking.

    ID is generated before dispatch for idempotency.
    """
    id: str
    client_id: str
    restaurant_id: str
    date: str  # YYYY-MM-DD
    time: str  # HH:MM
    party_size: int
    special_requests: Optional[str] = None
    products: List[ProductInput] = None  # type: ignore

    def __post_init__(self) -> None:
        # Initialize products to empty list if None
        if self.products is None:
            object.__setattr__(self, "products", [])


class CreateBookingHandler:
    """Handler for creating bookings."""

    def __init__(
        self,
        booking_repository: BookingRepositoryInterface,
        event_bus: EventBusInterface
    ):
        self._repository = booking_repository
        self._event_bus = event_bus

    def handle(self, command: CreateBookingCommand) -> None:
        """Handle the create booking command.

        Args:
            command: The command with booking data.
        """
        # Create value objects
        time_slot = TimeSlot.from_strings(command.date, command.time)
        party_size = PartySize.from_int(command.party_size)

        # Create booking entity
        booking = Booking.create(
            id=BookingId.from_string(command.id),
            client_id=ClientId.from_string(command.client_id),
            restaurant_id=RestaurantId.from_string(command.restaurant_id),
            time_slot=time_slot,
            party_size=party_size,
            special_requests=command.special_requests
        )

        # Add products
        for product_input in command.products:
            product_type = ProductType(product_input.product_type)
            booking.add_product(product_type, product_input.quantity)

        # Persist
        self._repository.save(booking)

        # Publish events
        events = booking.release_events()
        self._event_bus.publish(events)

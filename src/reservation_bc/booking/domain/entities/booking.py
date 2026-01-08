from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List

from src.shared.domain import BaseEntity, DomainEvent
from ..value_objects import (
    BookingId, ClientId, RestaurantId, PartySize, TimeSlot, Money
)
from ..enums import BookingStatus, ProductType
from ..events import (
    BookingCreatedEvent,
    BookingConfirmedEvent,
    BookingCancelledEvent,
    BookingCompletedEvent,
    BookingMarkedNoShowEvent,
)
from ..exceptions import (
    BookingCannotBeConfirmedException,
    BookingCannotBeCancelledException,
    BookingCannotBeCompletedException,
    BookingCannotBeMarkedNoShowException,
)
from .booking_product import BookingProduct


@dataclass(kw_only=True)
class Booking(BaseEntity):
    """Booking aggregate root.

    Represents a restaurant reservation with all its associated data.
    Controls access to child entities (BookingProduct).
    """
    id: BookingId
    client_id: ClientId
    restaurant_id: RestaurantId
    time_slot: TimeSlot
    party_size: PartySize
    status: BookingStatus
    special_requests: Optional[str] = None
    confirmed_at: Optional[datetime] = None
    cancelled_at: Optional[datetime] = None
    cancellation_reason: Optional[str] = None
    completed_at: Optional[datetime] = None
    no_show_at: Optional[datetime] = None
    products: List[BookingProduct] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)

    @classmethod
    def create(
        cls,
        id: BookingId,
        client_id: ClientId,
        restaurant_id: RestaurantId,
        time_slot: TimeSlot,
        party_size: PartySize,
        special_requests: Optional[str] = None
    ) -> "Booking":
        """Factory method to create a new booking.

        Creates a booking in PENDING status and records BookingCreatedEvent.

        Args:
            id: Unique booking identifier.
            client_id: Reference to the client making the booking.
            restaurant_id: Reference to the restaurant.
            time_slot: Date and time of the reservation.
            party_size: Number of guests.
            special_requests: Optional special requests.

        Returns:
            A new Booking instance with BookingCreatedEvent recorded.
        """
        booking = cls(
            id=id,
            client_id=client_id,
            restaurant_id=restaurant_id,
            time_slot=time_slot,
            party_size=party_size,
            status=BookingStatus.default(),
            special_requests=special_requests,
            created_at=datetime.utcnow()
        )

        booking.record_event(BookingCreatedEvent.from_entity(booking))

        return booking

    @classmethod
    def reconstitute(
        cls,
        id: BookingId,
        client_id: ClientId,
        restaurant_id: RestaurantId,
        time_slot: TimeSlot,
        party_size: PartySize,
        status: BookingStatus,
        special_requests: Optional[str],
        confirmed_at: Optional[datetime],
        cancelled_at: Optional[datetime],
        cancellation_reason: Optional[str],
        completed_at: Optional[datetime],
        no_show_at: Optional[datetime],
        products: List[BookingProduct],
        created_at: datetime
    ) -> "Booking":
        """Reconstitute a booking from persistence.

        Does not record events - used only for hydration from database.

        Returns:
            A Booking instance without any recorded events.
        """
        return cls(
            id=id,
            client_id=client_id,
            restaurant_id=restaurant_id,
            time_slot=time_slot,
            party_size=party_size,
            status=status,
            special_requests=special_requests,
            confirmed_at=confirmed_at,
            cancelled_at=cancelled_at,
            cancellation_reason=cancellation_reason,
            completed_at=completed_at,
            no_show_at=no_show_at,
            products=products,
            created_at=created_at
        )

    # ==================== Business Logic ====================

    def add_product(self, product_type: ProductType, quantity: int) -> None:
        """Add a product to the booking.

        Args:
            product_type: The type of product to add.
            quantity: Number of units.
        """
        product = BookingProduct.create(
            booking_id=self.id,
            product_type=product_type,
            quantity=quantity
        )
        self.products.append(product)

    def get_products(self) -> List[BookingProduct]:
        """Get all products in this booking."""
        return self.products.copy()

    def get_total_price(self) -> Money:
        """Calculate the total price for all products in this booking."""
        total = Money.zero()
        for product in self.products:
            total = total.add(product.get_total_price())
        return total

    def confirm(self) -> None:
        """Confirm the booking.

        Raises:
            BookingCannotBeConfirmedException: If not in PENDING status.
        """
        if not self.status.can_confirm():
            raise BookingCannotBeConfirmedException(
                self.id.value,
                self.status.value
            )

        self.status = BookingStatus.CONFIRMED
        self.confirmed_at = datetime.utcnow()

        self.record_event(BookingConfirmedEvent.from_entity(self))

    def cancel(self, reason: Optional[str] = None) -> None:
        """Cancel the booking.

        Args:
            reason: Optional reason for cancellation.

        Raises:
            BookingCannotBeCancelledException: If cannot be cancelled.
        """
        if not self.status.can_cancel():
            raise BookingCannotBeCancelledException(
                self.id.value,
                self.status.value
            )

        self.status = BookingStatus.CANCELLED
        self.cancelled_at = datetime.utcnow()
        self.cancellation_reason = reason

        self.record_event(BookingCancelledEvent.from_entity(self))

    def complete(self) -> None:
        """Mark the booking as completed.

        Raises:
            BookingCannotBeCompletedException: If not in CONFIRMED status.
        """
        if not self.status.can_complete():
            raise BookingCannotBeCompletedException(
                self.id.value,
                self.status.value
            )

        self.status = BookingStatus.COMPLETED
        self.completed_at = datetime.utcnow()

        self.record_event(BookingCompletedEvent.from_entity(self))

    def mark_as_no_show(self) -> None:
        """Mark the booking as a no-show.

        Raises:
            BookingCannotBeMarkedNoShowException: If not in CONFIRMED status.
        """
        if not self.status.can_mark_no_show():
            raise BookingCannotBeMarkedNoShowException(
                self.id.value,
                self.status.value
            )

        self.status = BookingStatus.NO_SHOW
        self.no_show_at = datetime.utcnow()

        self.record_event(BookingMarkedNoShowEvent.from_entity(self))

    def update_party_size(self, party_size: PartySize) -> None:
        """Update the party size.

        Args:
            party_size: New party size.
        """
        self.party_size = party_size

    def update_time_slot(self, time_slot: TimeSlot) -> None:
        """Update the time slot.

        Args:
            time_slot: New time slot.
        """
        self.time_slot = time_slot

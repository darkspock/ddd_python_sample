from dataclasses import dataclass
from typing import Optional

from ...domain.value_objects import BookingId
from ...domain.interfaces import BookingRepositoryInterface
from src.shared.application.interfaces import EventBusInterface


@dataclass(frozen=True)
class CancelBookingCommand:
    """Command to cancel a booking."""
    booking_id: str
    reason: Optional[str] = None


class CancelBookingHandler:
    """Handler for cancelling bookings."""

    def __init__(
        self,
        booking_repository: BookingRepositoryInterface,
        event_bus: EventBusInterface
    ):
        self._repository = booking_repository
        self._event_bus = event_bus

    def handle(self, command: CancelBookingCommand) -> None:
        """Handle the cancel booking command.

        Args:
            command: The command with booking ID and optional reason.

        Raises:
            BookingNotFoundException: If booking not found.
            BookingCannotBeCancelledException: If booking cannot be cancelled.
        """
        # Load booking
        booking_id = BookingId.from_string(command.booking_id)
        booking = self._repository.get_by_id(booking_id)

        # Cancel (business logic in entity)
        booking.cancel(command.reason)

        # Persist
        self._repository.save(booking)

        # Publish events
        events = booking.release_events()
        self._event_bus.publish(events)

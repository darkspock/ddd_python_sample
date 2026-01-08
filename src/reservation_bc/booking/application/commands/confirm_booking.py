from dataclasses import dataclass

from ...domain.value_objects import BookingId
from ...domain.interfaces import BookingRepositoryInterface
from src.shared.application.interfaces import EventBusInterface


@dataclass(frozen=True)
class ConfirmBookingCommand:
    """Command to confirm a booking."""
    booking_id: str


class ConfirmBookingHandler:
    """Handler for confirming bookings."""

    def __init__(
        self,
        booking_repository: BookingRepositoryInterface,
        event_bus: EventBusInterface
    ):
        self._repository = booking_repository
        self._event_bus = event_bus

    def handle(self, command: ConfirmBookingCommand) -> None:
        """Handle the confirm booking command.

        Args:
            command: The command with booking ID.

        Raises:
            BookingNotFoundException: If booking not found.
            BookingCannotBeConfirmedException: If booking cannot be confirmed.
        """
        # Load booking
        booking_id = BookingId.from_string(command.booking_id)
        booking = self._repository.get_by_id(booking_id)

        # Confirm (business logic in entity)
        booking.confirm()

        # Persist
        self._repository.save(booking)

        # Publish events
        events = booking.release_events()
        self._event_bus.publish(events)

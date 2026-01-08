from dataclasses import dataclass

from ...domain.value_objects import BookingId
from ...domain.interfaces import BookingRepositoryInterface
from ...domain.exceptions import BookingNotFoundException
from ..dtos import BookingDto


@dataclass(frozen=True)
class GetBookingByIdQuery:
    """Query to retrieve a booking by ID."""
    booking_id: str


class GetBookingByIdHandler:
    """Handler for getting a booking by ID."""

    def __init__(self, booking_repository: BookingRepositoryInterface):
        self._repository = booking_repository

    def handle(self, query: GetBookingByIdQuery) -> BookingDto:
        """Handle the get booking query.

        Args:
            query: The query with booking ID.

        Returns:
            BookingDto with booking data.

        Raises:
            BookingNotFoundException: If booking not found.
        """
        booking_id = BookingId.from_string(query.booking_id)
        booking = self._repository.find_by_id(booking_id)

        if booking is None:
            raise BookingNotFoundException(query.booking_id)

        return BookingDto.from_entity(booking)

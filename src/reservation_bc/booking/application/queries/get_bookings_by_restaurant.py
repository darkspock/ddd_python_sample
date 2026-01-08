from dataclasses import dataclass
from typing import List

from ...domain.value_objects import RestaurantId
from ...domain.interfaces import BookingRepositoryInterface
from ..dtos import BookingDto


@dataclass(frozen=True)
class GetBookingsByRestaurantQuery:
    """Query to retrieve all bookings for a restaurant."""
    restaurant_id: str


class GetBookingsByRestaurantHandler:
    """Handler for getting bookings by restaurant."""

    def __init__(self, booking_repository: BookingRepositoryInterface):
        self._repository = booking_repository

    def handle(self, query: GetBookingsByRestaurantQuery) -> List[BookingDto]:
        """Handle the get bookings by restaurant query.

        Args:
            query: The query with restaurant ID.

        Returns:
            List of BookingDto for the restaurant.
        """
        restaurant_id = RestaurantId.from_string(query.restaurant_id)
        bookings = self._repository.find_by_restaurant_id(restaurant_id)

        return [BookingDto.from_entity(b) for b in bookings]

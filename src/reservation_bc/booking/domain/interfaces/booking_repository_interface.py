from abc import ABC, abstractmethod
from typing import Optional, List

from ..entities import Booking
from ..value_objects import BookingId, RestaurantId


class BookingRepositoryInterface(ABC):
    """Repository interface for Booking aggregate.

    Defines the contract for booking persistence.
    """

    @abstractmethod
    def save(self, booking: Booking) -> None:
        """Save a booking (create or update).

        Args:
            booking: The booking entity to persist.
        """
        pass

    @abstractmethod
    def find_by_id(self, id: BookingId) -> Optional[Booking]:
        """Find a booking by ID.

        Args:
            id: The booking's identifier.

        Returns:
            The booking if found, None otherwise.
        """
        pass

    @abstractmethod
    def get_by_id(self, id: BookingId) -> Booking:
        """Get a booking by ID or raise exception.

        Args:
            id: The booking's identifier.

        Returns:
            The booking entity.

        Raises:
            BookingNotFoundException: If booking not found.
        """
        pass

    @abstractmethod
    def find_by_restaurant_id(self, restaurant_id: RestaurantId) -> List[Booking]:
        """Find all bookings for a restaurant.

        Args:
            restaurant_id: The restaurant's identifier.

        Returns:
            List of bookings for the restaurant.
        """
        pass

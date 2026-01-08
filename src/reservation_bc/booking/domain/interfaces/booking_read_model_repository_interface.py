from abc import ABC, abstractmethod
from typing import Optional, List, Tuple

from ..read_models import BookingListItemRM
from ..value_objects import RestaurantId, ClientId


class BookingReadModelRepositoryInterface(ABC):
    """Repository interface for booking read models.

    Used for queries that need denormalized data for performance.
    """

    @abstractmethod
    def find_paginated(
        self,
        restaurant_id: Optional[RestaurantId] = None,
        client_id: Optional[ClientId] = None,
        client_name: Optional[str] = None,
        status: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[BookingListItemRM], int]:
        """Find bookings with filters and pagination.

        Args:
            restaurant_id: Filter by restaurant.
            client_id: Filter by client.
            client_name: Filter by client name (partial match).
            status: Filter by status.
            date_from: Filter by date range start (YYYY-MM-DD).
            date_to: Filter by date range end (YYYY-MM-DD).
            limit: Maximum number of results.
            offset: Number of results to skip.

        Returns:
            Tuple of (list of read models, total count).
        """
        pass

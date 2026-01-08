from dataclasses import dataclass
from typing import Optional, List

from ...domain.value_objects import RestaurantId, ClientId
from ...domain.interfaces import BookingReadModelRepositoryInterface
from ...domain.read_models import BookingListItemRM


@dataclass
class PaginatedResult:
    """Generic paginated result container."""
    items: List[BookingListItemRM]
    total: int
    page: int
    per_page: int

    @property
    def total_pages(self) -> int:
        """Calculate total number of pages."""
        if self.per_page == 0:
            return 0
        return (self.total + self.per_page - 1) // self.per_page


@dataclass(frozen=True)
class IndexBookingsQuery:
    """Query to search and paginate bookings."""
    restaurant_id: Optional[str] = None
    client_id: Optional[str] = None
    client_name: Optional[str] = None
    status: Optional[str] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    page: int = 1
    per_page: int = 20


class IndexBookingsHandler:
    """Handler for searching bookings with pagination."""

    def __init__(
        self,
        read_model_repository: BookingReadModelRepositoryInterface
    ):
        self._repository = read_model_repository

    def handle(self, query: IndexBookingsQuery) -> PaginatedResult:
        """Handle the index bookings query.

        Args:
            query: The query with search filters and pagination.

        Returns:
            PaginatedResult with BookingListItemRM items.
        """
        # Calculate offset from page
        offset = (query.page - 1) * query.per_page

        # Convert IDs to value objects if provided
        restaurant_id = (
            RestaurantId.from_string(query.restaurant_id)
            if query.restaurant_id else None
        )
        client_id = (
            ClientId.from_string(query.client_id)
            if query.client_id else None
        )

        # Query repository
        items, total = self._repository.find_paginated(
            restaurant_id=restaurant_id,
            client_id=client_id,
            client_name=query.client_name,
            status=query.status,
            date_from=query.date_from,
            date_to=query.date_to,
            limit=query.per_page,
            offset=offset
        )

        return PaginatedResult(
            items=items,
            total=total,
            page=query.page,
            per_page=query.per_page
        )

from typing import List

from src.reservation_bc.booking.application.dtos import BookingDto, BookingProductDto
from src.reservation_bc.booking.application.queries.index_bookings import PaginatedResult
from src.reservation_bc.booking.domain.read_models import BookingListItemRM
from ..schemas import (
    BookingResponse,
    BookingProductResponse,
    BookingListResponse,
    BookingListItemResponse,
    PaginationMeta,
)


class BookingMapper:
    """Maps between DTOs and HTTP response schemas."""

    @staticmethod
    def to_response(dto: BookingDto) -> BookingResponse:
        """Convert BookingDto to BookingResponse."""
        return BookingResponse(
            id=dto.id,
            client_id=dto.client_id,
            restaurant_id=dto.restaurant_id,
            date=dto.date,
            time=dto.time,
            party_size=dto.party_size,
            status=dto.status,
            special_requests=dto.special_requests,
            confirmed_at=dto.confirmed_at,
            cancelled_at=dto.cancelled_at,
            cancellation_reason=dto.cancellation_reason,
            completed_at=dto.completed_at,
            no_show_at=dto.no_show_at,
            products=[
                BookingMapper._product_to_response(p) for p in dto.products
            ],
            total_price_cents=dto.total_price_cents,
            created_at=dto.created_at
        )

    @staticmethod
    def _product_to_response(dto: BookingProductDto) -> BookingProductResponse:
        """Convert BookingProductDto to BookingProductResponse."""
        return BookingProductResponse(
            id=dto.id,
            product_type=dto.product_type,
            product_label=dto.product_label,
            quantity=dto.quantity,
            unit_price_cents=dto.unit_price_cents,
            total_price_cents=dto.total_price_cents
        )

    @staticmethod
    def to_list_response(result: PaginatedResult) -> BookingListResponse:
        """Convert PaginatedResult to BookingListResponse."""
        return BookingListResponse(
            items=[
                BookingMapper._list_item_to_response(item)
                for item in result.items
            ],
            meta=PaginationMeta(
                total=result.total,
                page=result.page,
                per_page=result.per_page,
                total_pages=result.total_pages
            )
        )

    @staticmethod
    def _list_item_to_response(rm: BookingListItemRM) -> BookingListItemResponse:
        """Convert BookingListItemRM to BookingListItemResponse."""
        return BookingListItemResponse(
            id=rm.id,
            client_id=rm.client_id,
            client_name=rm.client_name,
            restaurant_id=rm.restaurant_id,
            date=rm.date,
            time=rm.time,
            party_size=rm.party_size,
            status=rm.status,
            total_price_cents=rm.total_price_cents,
            created_at=rm.created_at
        )

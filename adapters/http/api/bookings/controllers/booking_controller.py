from typing import Optional, List

from src.shared.application.interfaces import CommandBusInterface, QueryBusInterface
from src.reservation_bc.booking.domain.value_objects import BookingId
from src.reservation_bc.booking.application.commands import (
    CreateBookingCommand, ProductInput,
    ConfirmBookingCommand,
    CancelBookingCommand,
)
from src.reservation_bc.booking.application.queries import (
    GetBookingByIdQuery,
    GetBookingsByRestaurantQuery,
    IndexBookingsQuery,
)
from ..schemas import (
    CreateBookingRequest,
    CancelBookingRequest,
    BookingResponse,
    BookingListResponse,
)
from ..mappers import BookingMapper


class BookingController:
    """Controller for booking endpoints.

    Uses CommandBus for write operations (void) and QueryBus for reads.
    After a command, queries for updated data to return (CQRS pattern).
    """

    def __init__(
        self,
        command_bus: CommandBusInterface,
        query_bus: QueryBusInterface,
    ):
        self._command_bus = command_bus
        self._query_bus = query_bus

    def create_booking(self, request: CreateBookingRequest) -> BookingResponse:
        """Create a new booking."""
        booking_id = BookingId.generate()

        products = [
            ProductInput(
                product_type=p.product_type,
                quantity=p.quantity
            )
            for p in request.products
        ]

        command = CreateBookingCommand(
            id=booking_id.value,
            client_id=request.client_id,
            restaurant_id=request.restaurant_id,
            date=request.date,
            time=request.time,
            party_size=request.party_size,
            special_requests=request.special_requests,
            products=products
        )

        # Dispatch command (void)
        self._command_bus.dispatch(command)

        # Query for created booking
        query = GetBookingByIdQuery(booking_id=booking_id.value)
        dto = self._query_bus.ask(query)
        return BookingMapper.to_response(dto)

    def confirm_booking(self, booking_id: str) -> BookingResponse:
        """Confirm a booking."""
        command = ConfirmBookingCommand(booking_id=booking_id)

        # Dispatch command (void)
        self._command_bus.dispatch(command)

        # Query for updated booking
        query = GetBookingByIdQuery(booking_id=booking_id)
        dto = self._query_bus.ask(query)
        return BookingMapper.to_response(dto)

    def cancel_booking(
        self,
        booking_id: str,
        request: CancelBookingRequest
    ) -> BookingResponse:
        """Cancel a booking."""
        command = CancelBookingCommand(
            booking_id=booking_id,
            reason=request.reason
        )

        # Dispatch command (void)
        self._command_bus.dispatch(command)

        # Query for updated booking
        query = GetBookingByIdQuery(booking_id=booking_id)
        dto = self._query_bus.ask(query)
        return BookingMapper.to_response(dto)

    def get_booking(self, booking_id: str) -> BookingResponse:
        """Get a booking by ID."""
        query = GetBookingByIdQuery(booking_id=booking_id)
        dto = self._query_bus.ask(query)
        return BookingMapper.to_response(dto)

    def get_bookings_by_restaurant(
        self,
        restaurant_id: str
    ) -> List[BookingResponse]:
        """Get all bookings for a restaurant."""
        query = GetBookingsByRestaurantQuery(restaurant_id=restaurant_id)
        dtos = self._query_bus.ask(query)
        return [BookingMapper.to_response(dto) for dto in dtos]

    def index_bookings(
        self,
        restaurant_id: Optional[str] = None,
        client_id: Optional[str] = None,
        client_name: Optional[str] = None,
        status: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        page: int = 1,
        per_page: int = 20
    ) -> BookingListResponse:
        """Search bookings with pagination."""
        query = IndexBookingsQuery(
            restaurant_id=restaurant_id,
            client_id=client_id,
            client_name=client_name,
            status=status,
            date_from=date_from,
            date_to=date_to,
            page=page,
            per_page=per_page
        )
        result = self._query_bus.ask(query)
        return BookingMapper.to_list_response(result)

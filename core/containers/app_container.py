"""Application container for dependency injection.

Provides all handlers for CommandBus and QueryBus resolution by convention.
Handler naming: CreateBookingCommandHandler -> create_booking_command_handler
"""
from sqlalchemy.orm import Session

from src.shared.infrastructure.bus import SimpleEventBus
from src.reservation_bc.booking.infrastructure.repositories import (
    BookingRepository, BookingReadModelRepository
)
from src.reservation_bc.booking.application.commands import (
    CreateBookingHandler, ConfirmBookingHandler, CancelBookingHandler
)
from src.reservation_bc.booking.application.queries import (
    GetBookingByIdHandler, GetBookingsByRestaurantHandler, IndexBookingsHandler
)
from src.client_bc.client.infrastructure.repositories import ClientRepository
from src.client_bc.client.application.commands import CreateClientHandler
from src.client_bc.client.application.queries import GetClientByIdHandler


class AppContainer:
    """Application container that provides handlers by naming convention.

    The CommandBus and QueryBus resolve handlers by converting:
    - CreateBookingCommand -> create_booking_command_handler
    - GetBookingByIdQuery -> get_booking_by_id_query_handler
    """

    def __init__(self, session: Session):
        self._session = session
        self._event_bus = SimpleEventBus()

        # Repositories
        self._booking_repo = BookingRepository(session)
        self._booking_read_model_repo = BookingReadModelRepository(session)
        self._client_repo = ClientRepository(session)

    # ===================
    # Command Handlers
    # ===================

    def create_booking_command_handler(self) -> CreateBookingHandler:
        """Provide CreateBookingHandler."""
        return CreateBookingHandler(self._booking_repo, self._event_bus)

    def confirm_booking_command_handler(self) -> ConfirmBookingHandler:
        """Provide ConfirmBookingHandler."""
        return ConfirmBookingHandler(self._booking_repo, self._event_bus)

    def cancel_booking_command_handler(self) -> CancelBookingHandler:
        """Provide CancelBookingHandler."""
        return CancelBookingHandler(self._booking_repo, self._event_bus)

    def create_client_command_handler(self) -> CreateClientHandler:
        """Provide CreateClientHandler."""
        return CreateClientHandler(self._client_repo, self._event_bus)

    # ===================
    # Query Handlers
    # ===================

    def get_booking_by_id_query_handler(self) -> GetBookingByIdHandler:
        """Provide GetBookingByIdHandler."""
        return GetBookingByIdHandler(self._booking_repo)

    def get_bookings_by_restaurant_query_handler(self) -> GetBookingsByRestaurantHandler:
        """Provide GetBookingsByRestaurantHandler."""
        return GetBookingsByRestaurantHandler(self._booking_repo)

    def index_bookings_query_handler(self) -> IndexBookingsHandler:
        """Provide IndexBookingsHandler."""
        return IndexBookingsHandler(self._booking_read_model_repo)

    def get_client_by_id_query_handler(self) -> GetClientByIdHandler:
        """Provide GetClientByIdHandler."""
        return GetClientByIdHandler(self._client_repo)

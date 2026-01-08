import re
from typing import Any, Dict, Type, TypeVar

from src.shared.application.interfaces.query_bus_interface import (
    Query,
    QueryBusInterface,
)

TResult = TypeVar('TResult')


class QueryBus(QueryBusInterface):
    """Query bus that resolves handlers by convention.

    Handlers are resolved by naming convention:
    - GetBookingByIdQuery -> get_booking_by_id_query_handler
    """

    def __init__(self, container: Any) -> None:
        """Initialize QueryBus with container dependency.

        Args:
            container: Container instance for resolving handlers.
        """
        self._container = container
        self._handlers_cache: Dict[Type[Query], Any] = {}

    def ask(self, query: Query) -> Any:
        """Execute a query and return the result.

        Queries read state and return DTOs.

        Args:
            query: The query to execute.

        Returns:
            Result from the handler (DTO or collection).
        """
        query_type = type(query)

        # Cache handler to avoid repeated lookups
        if query_type in self._handlers_cache:
            handler_instance = self._handlers_cache[query_type]()
            return handler_instance.handle(query)

        # Find handler by convention: GetBookingByIdQuery -> get_booking_by_id_query_handler
        handler_name = f"{query_type.__name__}Handler"
        handler_provider_name = self._camel_to_snake(handler_name)

        handler_provider = getattr(self._container, handler_provider_name)
        self._handlers_cache[query_type] = handler_provider
        handler_instance = handler_provider()
        return handler_instance.handle(query)

    @staticmethod
    def _camel_to_snake(name: str) -> str:
        """Convert CamelCase to snake_case."""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

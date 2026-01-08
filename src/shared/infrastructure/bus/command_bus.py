import re
from typing import Any, Dict, Type

from src.shared.application.interfaces.command_bus_interface import (
    Command,
    CommandBusInterface,
)


class CommandBus(CommandBusInterface):
    """Command bus that resolves handlers by convention.

    Handlers are resolved by naming convention:
    - CreateBookingCommand -> create_booking_command_handler
    """

    def __init__(self, container: Any) -> None:
        """Initialize CommandBus with container dependency.

        Args:
            container: Container instance for resolving handlers.
        """
        self._container = container
        self._handlers_cache: Dict[Type[Command], Any] = {}

    def dispatch(self, command: Command) -> None:
        """Dispatch a command to its handler.

        Commands change state and return nothing (void).

        Args:
            command: The command to dispatch.
        """
        command_type = type(command)

        # Cache handler to avoid repeated lookups
        if command_type in self._handlers_cache:
            handler_instance = self._handlers_cache[command_type]()
            handler_instance.handle(command)
            return

        # Find handler by convention: CreateBookingCommand -> create_booking_command_handler
        handler_name = f"{command_type.__name__}Handler"
        handler_provider_name = self._camel_to_snake(handler_name)

        handler_provider = getattr(self._container, handler_provider_name)
        self._handlers_cache[command_type] = handler_provider
        handler_instance = handler_provider()
        handler_instance.handle(command)

    @staticmethod
    def _camel_to_snake(name: str) -> str:
        """Convert CamelCase to snake_case."""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

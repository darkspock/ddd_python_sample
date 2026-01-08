from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Command:
    """Base class for commands.

    Commands represent an intent to change state.
    They are immutable and contain all data needed for the operation.
    """
    pass


class CommandHandlerInterface(ABC):
    """Interface for command handlers.

    Each command has exactly one handler that executes the operation.
    """

    @abstractmethod
    def handle(self, command: Command) -> None:
        """Handle the command.

        Args:
            command: The command to handle.
        """
        pass


class CommandBusInterface(ABC):
    """Interface for the command bus.

    Routes commands to their handlers and executes them.
    """

    @abstractmethod
    def dispatch(self, command: Command) -> Any:
        """Dispatch a command to its handler.

        Args:
            command: The command to dispatch.

        Returns:
            Result from the handler (if any).
        """
        pass

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Query:
    """Base class for queries.

    Queries represent a request for data.
    They are immutable and do not change state.
    """
    pass


class QueryHandlerInterface(ABC):
    """Interface for query handlers.

    Each query has exactly one handler that retrieves the data.
    """

    @abstractmethod
    def handle(self, query: Query) -> Any:
        """Handle the query.

        Args:
            query: The query to handle.

        Returns:
            The query result (DTO or collection).
        """
        pass


class QueryBusInterface(ABC):
    """Interface for the query bus.

    Routes queries to their handlers and returns results.
    """

    @abstractmethod
    def ask(self, query: Query) -> Any:
        """Execute a query and return the result.

        Args:
            query: The query to execute.

        Returns:
            Result from the handler.
        """
        pass

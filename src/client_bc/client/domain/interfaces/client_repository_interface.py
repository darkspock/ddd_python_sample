from abc import ABC, abstractmethod
from typing import Optional

from ..entities import Client
from ..value_objects import ClientId


class ClientRepositoryInterface(ABC):
    """Repository interface for Client aggregate.

    Defines the contract for client persistence.
    Implementation details are in the infrastructure layer.
    """

    @abstractmethod
    def save(self, client: Client) -> None:
        """Save a client (create or update).

        Args:
            client: The client entity to persist.
        """
        pass

    @abstractmethod
    def find_by_id(self, id: ClientId) -> Optional[Client]:
        """Find a client by ID.

        Args:
            id: The client's identifier.

        Returns:
            The client if found, None otherwise.
        """
        pass

    @abstractmethod
    def get_by_id(self, id: ClientId) -> Client:
        """Get a client by ID or raise exception.

        Args:
            id: The client's identifier.

        Returns:
            The client entity.

        Raises:
            ClientNotFoundException: If client not found.
        """
        pass

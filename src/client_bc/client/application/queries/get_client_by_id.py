from dataclasses import dataclass

from ...domain.value_objects import ClientId
from ...domain.interfaces import ClientRepositoryInterface
from ...domain.exceptions import ClientNotFoundException
from ..dtos import ClientDto


@dataclass(frozen=True)
class GetClientByIdQuery:
    """Query to retrieve a client by ID."""
    client_id: str


class GetClientByIdHandler:
    """Handler for getting a client by ID.

    Returns client data or raises exception if not found.
    """

    def __init__(self, client_repository: ClientRepositoryInterface):
        self._repository = client_repository

    def handle(self, query: GetClientByIdQuery) -> ClientDto:
        """Handle the get client query.

        Args:
            query: The query with client ID.

        Returns:
            ClientDto with client data.

        Raises:
            ClientNotFoundException: If client not found.
        """
        client_id = ClientId.from_string(query.client_id)
        client = self._repository.find_by_id(client_id)

        if client is None:
            raise ClientNotFoundException(query.client_id)

        return ClientDto.from_entity(client)

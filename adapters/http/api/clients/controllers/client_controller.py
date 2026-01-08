from src.shared.application.interfaces import CommandBusInterface, QueryBusInterface
from src.client_bc.client.domain.value_objects import ClientId
from src.client_bc.client.application.commands import CreateClientCommand
from src.client_bc.client.application.queries import GetClientByIdQuery
from ..schemas import CreateClientRequest, ClientResponse
from ..mappers import ClientMapper


class ClientController:
    """Controller for client endpoints.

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

    def create_client(self, request: CreateClientRequest) -> ClientResponse:
        """Create a new client.

        Args:
            request: The request with client data.

        Returns:
            ClientResponse with created client data.
        """
        # Generate ID before command
        client_id = ClientId.generate()

        command = CreateClientCommand(
            id=client_id.value,
            name=request.name,
            email=request.email,
            phone=request.phone
        )

        # Dispatch command (void)
        self._command_bus.dispatch(command)

        # Query for created client
        query = GetClientByIdQuery(client_id=client_id.value)
        dto = self._query_bus.ask(query)
        return ClientMapper.to_response(dto)

    def get_client(self, client_id: str) -> ClientResponse:
        """Get a client by ID.

        Args:
            client_id: The client's ID.

        Returns:
            ClientResponse with client data.

        Raises:
            ClientNotFoundException: If client not found.
        """
        query = GetClientByIdQuery(client_id=client_id)
        dto = self._query_bus.ask(query)
        return ClientMapper.to_response(dto)

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.shared.infrastructure.database import get_session
from src.shared.infrastructure.bus import CommandBus, QueryBus
from src.client_bc.client.domain.exceptions import ClientNotFoundException
from core.containers import AppContainer

from ..controllers import ClientController
from ..schemas import CreateClientRequest, ClientResponse


router = APIRouter(prefix="/clients", tags=["clients"])


def get_controller(session: Session = Depends(get_session)) -> ClientController:
    """Dependency injection for ClientController with buses."""
    container = AppContainer(session)
    command_bus = CommandBus(container)
    query_bus = QueryBus(container)

    return ClientController(
        command_bus=command_bus,
        query_bus=query_bus,
    )


@router.post("", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def create_client(
    request: CreateClientRequest,
    controller: ClientController = Depends(get_controller)
) -> ClientResponse:
    """Create a new client."""
    return controller.create_client(request)


@router.get("/{client_id}", response_model=ClientResponse)
def get_client(
    client_id: str,
    controller: ClientController = Depends(get_controller)
) -> ClientResponse:
    """Get a client by ID."""
    try:
        return controller.get_client(client_id)
    except ClientNotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

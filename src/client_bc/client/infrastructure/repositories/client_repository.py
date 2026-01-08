from typing import Optional
from sqlalchemy.orm import Session

from ...domain.entities import Client
from ...domain.value_objects import ClientId
from ...domain.interfaces import ClientRepositoryInterface
from ...domain.exceptions import ClientNotFoundException
from ..models import ClientModel


class ClientRepository(ClientRepositoryInterface):
    """SQLAlchemy implementation of ClientRepositoryInterface.

    Handles persistence of Client aggregate.
    """

    def __init__(self, session: Session):
        self._session = session

    def save(self, client: Client) -> None:
        """Save a client (create or update).

        Args:
            client: The client entity to persist.
        """
        model = self._session.query(ClientModel).filter(
            ClientModel.id == client.id.value
        ).first()

        if model:
            # Update existing
            model.name = client.name
            model.email = client.email
            model.phone = client.phone
        else:
            # Create new
            model = self._to_model(client)
            self._session.add(model)

        self._session.commit()

    def find_by_id(self, id: ClientId) -> Optional[Client]:
        """Find a client by ID.

        Args:
            id: The client's identifier.

        Returns:
            The client if found, None otherwise.
        """
        model = self._session.query(ClientModel).filter(
            ClientModel.id == id.value
        ).first()

        return self._to_entity(model) if model else None

    def get_by_id(self, id: ClientId) -> Client:
        """Get a client by ID or raise exception.

        Args:
            id: The client's identifier.

        Returns:
            The client entity.

        Raises:
            ClientNotFoundException: If client not found.
        """
        client = self.find_by_id(id)
        if client is None:
            raise ClientNotFoundException(id.value)
        return client

    def _to_entity(self, model: ClientModel) -> Client:
        """Convert SQLAlchemy model to domain entity.

        Args:
            model: The database model.

        Returns:
            Client entity (reconstituted, no events).
        """
        return Client.reconstitute(
            id=ClientId.from_string(model.id),
            name=model.name,
            email=model.email,
            phone=model.phone,
            created_at=model.created_at
        )

    def _to_model(self, entity: Client) -> ClientModel:
        """Convert domain entity to SQLAlchemy model.

        Args:
            entity: The domain entity.

        Returns:
            SQLAlchemy model for persistence.
        """
        return ClientModel(
            id=entity.id.value,
            name=entity.name,
            email=entity.email,
            phone=entity.phone,
            created_at=entity.created_at
        )

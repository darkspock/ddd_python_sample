from src.client_bc.client.application.dtos import ClientDto
from ..schemas import ClientResponse


class ClientMapper:
    """Maps between DTOs and HTTP response schemas."""

    @staticmethod
    def to_response(dto: ClientDto) -> ClientResponse:
        """Convert ClientDto to ClientResponse."""
        return ClientResponse(
            id=dto.id,
            name=dto.name,
            email=dto.email,
            phone=dto.phone,
            created_at=dto.created_at
        )

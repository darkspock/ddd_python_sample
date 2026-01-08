from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class CreateClientRequest(BaseModel):
    """Request schema for creating a client."""
    name: str = Field(..., min_length=1, max_length=255)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=50)


class ClientResponse(BaseModel):
    """Response schema for a client."""
    id: str
    name: str
    email: Optional[str]
    phone: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

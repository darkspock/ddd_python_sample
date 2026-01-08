from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class ProductInputSchema(BaseModel):
    """Schema for product input in booking creation."""
    product_type: str = Field(..., description="Product type (table_reservation, menu, bottle_of_wine, event)")
    quantity: int = Field(..., ge=1, description="Quantity of the product")


class CreateBookingRequest(BaseModel):
    """Request schema for creating a booking."""
    client_id: str = Field(..., min_length=26, max_length=26)
    restaurant_id: str = Field(..., min_length=26, max_length=26)
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$", description="Date in YYYY-MM-DD format")
    time: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="Time in HH:MM format")
    party_size: int = Field(..., ge=1, le=20)
    special_requests: Optional[str] = None
    products: List[ProductInputSchema] = Field(default_factory=list)


class ConfirmBookingRequest(BaseModel):
    """Request schema for confirming a booking."""
    pass  # No additional data needed


class CancelBookingRequest(BaseModel):
    """Request schema for cancelling a booking."""
    reason: Optional[str] = None


class BookingProductResponse(BaseModel):
    """Response schema for a booking product."""
    id: str
    product_type: str
    product_label: str
    quantity: int
    unit_price_cents: int
    total_price_cents: int


class BookingResponse(BaseModel):
    """Response schema for a booking."""
    id: str
    client_id: str
    restaurant_id: str
    date: str
    time: str
    party_size: int
    status: str
    special_requests: Optional[str]
    confirmed_at: Optional[datetime]
    cancelled_at: Optional[datetime]
    cancellation_reason: Optional[str]
    completed_at: Optional[datetime]
    no_show_at: Optional[datetime]
    products: List[BookingProductResponse]
    total_price_cents: int
    created_at: datetime

    class Config:
        from_attributes = True


class PaginationMeta(BaseModel):
    """Response schema for pagination metadata."""
    total: int
    page: int
    per_page: int
    total_pages: int


class BookingListItemResponse(BaseModel):
    """Response schema for a booking list item."""
    id: str
    client_id: str
    client_name: str
    restaurant_id: str
    date: str
    time: str
    party_size: int
    status: str
    total_price_cents: int
    created_at: datetime


class BookingListResponse(BaseModel):
    """Response schema for paginated booking list."""
    items: List[BookingListItemResponse]
    meta: PaginationMeta

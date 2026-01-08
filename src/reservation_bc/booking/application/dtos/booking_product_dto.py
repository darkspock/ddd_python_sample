from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...domain.entities import BookingProduct


@dataclass
class BookingProductDto:
    """Data Transfer Object for BookingProduct entity."""
    id: str
    product_type: str
    product_label: str
    quantity: int
    unit_price_cents: int
    total_price_cents: int

    @classmethod
    def from_entity(cls, entity: "BookingProduct") -> "BookingProductDto":
        """Create DTO from BookingProduct entity."""
        return cls(
            id=entity.id.value,
            product_type=entity.product_type.value,
            product_label=entity.product_type.get_label(),
            quantity=entity.quantity,
            unit_price_cents=entity.unit_price.amount_cents,
            total_price_cents=entity.get_total_price().amount_cents
        )

from dataclasses import dataclass

from ..value_objects import BookingProductId, BookingId, Money
from ..enums import ProductType


@dataclass
class BookingProduct:
    """Entity representing a product line item within a booking.

    This is a child entity of the Booking aggregate.
    All access goes through the aggregate root (Booking).
    """
    id: BookingProductId
    booking_id: BookingId
    product_type: ProductType
    quantity: int
    unit_price: Money

    @classmethod
    def create(
        cls,
        booking_id: BookingId,
        product_type: ProductType,
        quantity: int
    ) -> "BookingProduct":
        """Factory method to create a new booking product.

        Automatically sets the unit price based on product type.

        Args:
            booking_id: The parent booking's ID.
            product_type: The type of product.
            quantity: Number of units.

        Returns:
            A new BookingProduct instance.
        """
        return cls(
            id=BookingProductId.generate(),
            booking_id=booking_id,
            product_type=product_type,
            quantity=quantity,
            unit_price=Money.from_cents(product_type.get_price_in_cents())
        )

    @classmethod
    def reconstitute(
        cls,
        id: BookingProductId,
        booking_id: BookingId,
        product_type: ProductType,
        quantity: int,
        unit_price: Money
    ) -> "BookingProduct":
        """Reconstitute a booking product from persistence.

        Args:
            id: The product line item ID.
            booking_id: The parent booking's ID.
            product_type: The type of product.
            quantity: Number of units.
            unit_price: The unit price at time of booking.

        Returns:
            A BookingProduct instance.
        """
        return cls(
            id=id,
            booking_id=booking_id,
            product_type=product_type,
            quantity=quantity,
            unit_price=unit_price
        )

    def get_total_price(self) -> Money:
        """Calculate the total price for this line item."""
        return self.unit_price.multiply(self.quantity)

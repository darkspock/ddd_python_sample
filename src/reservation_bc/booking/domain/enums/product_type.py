from enum import Enum


class ProductType(str, Enum):
    """Types of products that can be added to a booking.

    Each product type has an associated price in cents.
    """
    TABLE_RESERVATION = "table_reservation"
    MENU = "menu"
    BOTTLE_OF_WINE = "bottle_of_wine"
    EVENT = "event"

    def get_price_in_cents(self) -> int:
        """Get the unit price for this product type in cents."""
        prices = {
            ProductType.TABLE_RESERVATION: 0,
            ProductType.MENU: 4500,  # $45.00
            ProductType.BOTTLE_OF_WINE: 3500,  # $35.00
            ProductType.EVENT: 10000,  # $100.00
        }
        return prices[self]

    def get_label(self) -> str:
        """Get a human-readable label for this product type."""
        labels = {
            ProductType.TABLE_RESERVATION: "Table Reservation",
            ProductType.MENU: "Set Menu",
            ProductType.BOTTLE_OF_WINE: "Bottle of Wine",
            ProductType.EVENT: "Private Event",
        }
        return labels[self]

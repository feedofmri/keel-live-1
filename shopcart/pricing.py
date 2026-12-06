"""Pricing rules for a small shop. All amounts are in dollars and rounded to cents."""


def apply_discount(price: float, percent: float) -> float:
    """Return `price` reduced by `percent` percent."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price * (100 - percent) / 100, 2)


def bulk_discount(quantity: int) -> float:
    """Discount percent for buying `quantity` of one item: 10+ items get 5%, 50+ items get 15%."""
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    if quantity >= 50:
        return 15.0
    if quantity >= 10:
        return 5.0
    return 0.0


def line_total(unit_price: float, quantity: int) -> float:
    """Price of one cart line after the bulk discount."""
    gross = unit_price * quantity
    return apply_discount(gross, bulk_discount(quantity))


def with_tax(amount: float, rate_percent: float) -> float:
    """Add sales tax to `amount`."""
    if rate_percent < 0:
        raise ValueError("tax rate cannot be negative")
    return round(amount * (1 + rate_percent / 100), 2)


def cart_total(lines: list[tuple[float, int]], tax_percent: float = 0.0, coupon_percent: float = 0.0) -> float:
    """Total for a cart of (unit_price, quantity) lines. The coupon applies to the subtotal, then tax is added."""
    subtotal = sum(line_total(price, qty) for price, qty in lines)
    return with_tax(apply_discount(subtotal, coupon_percent), tax_percent)

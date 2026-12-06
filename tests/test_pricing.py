import pytest

from shopcart import apply_discount, bulk_discount, cart_total, line_total, with_tax


def test_discount_ten_percent():
    assert apply_discount(200.0, 10) == 180.0


def test_discount_zero_and_full():
    assert apply_discount(80.0, 0) == 80.0
    assert apply_discount(80.0, 100) == 0.0


def test_discount_rounds_to_cents():
    assert apply_discount(19.99, 15) == 16.99


def test_discount_rejects_bad_percent():
    with pytest.raises(ValueError):
        apply_discount(10.0, 101)
    with pytest.raises(ValueError):
        apply_discount(10.0, -1)


def test_bulk_discount_tiers():
    assert bulk_discount(1) == 0.0
    assert bulk_discount(9) == 0.0
    assert bulk_discount(10) == 5.0
    assert bulk_discount(49) == 5.0
    assert bulk_discount(50) == 15.0


def test_bulk_discount_rejects_negative():
    with pytest.raises(ValueError):
        bulk_discount(-3)


def test_line_total_without_bulk():
    assert line_total(4.0, 3) == 12.0


def test_line_total_with_bulk_discount():
    assert line_total(2.0, 10) == 19.0
    assert line_total(2.0, 50) == 85.0


def test_with_tax():
    assert with_tax(100.0, 8) == 108.0
    assert with_tax(19.99, 7.5) == 21.49


def test_with_tax_zero_rate():
    assert with_tax(55.5, 0) == 55.5


def test_cart_total_simple():
    assert cart_total([(10.0, 2), (5.0, 1)]) == 25.0


def test_cart_total_with_coupon_then_tax():
    assert cart_total([(100.0, 1)], tax_percent=10, coupon_percent=20) == 88.0


def test_cart_total_uses_bulk_discount_per_line():
    assert cart_total([(2.0, 10), (3.0, 2)]) == 25.0


def test_cart_total_empty_cart():
    assert cart_total([]) == 0.0

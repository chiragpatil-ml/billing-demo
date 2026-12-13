"""Promo codes and discount rules.

A promo code applies to the FIRST invoice of a subscription only.
Every renewal is charged at the full plan price.
"""

from datetime import date

from billing.models import PromoCode

PROMO_CODES = {
    "SAVE20": PromoCode("SAVE20", 20, date(2027, 12, 31)),
    "WELCOME10": PromoCode("WELCOME10", 10, date(2027, 12, 31)),
    "SUMMER50": PromoCode("SUMMER50", 50, date(2026, 8, 31)),
}


class InvalidPromoCode(ValueError):
    """The code does not exist or is no longer valid."""


def validate_code(code: str, today: date) -> PromoCode:
    """Return the promo code, or raise if it cannot be used today."""
    promo = PROMO_CODES.get(code)
    if promo is None:
        raise InvalidPromoCode(f"Unknown promo code: {code}")
    if today > promo.expires_on:
        raise InvalidPromoCode(f"Promo code expired: {code}")
    return promo


def discount_cents(price_cents: int, promo: PromoCode) -> int:
    """Discount amount in cents for one price."""
    return price_cents * promo.percent_off // 100

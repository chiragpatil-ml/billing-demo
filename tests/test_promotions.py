from datetime import date

import pytest

from billing.promotions import (
    InvalidPromoCode,
    discount_cents,
    validate_code,
)

TODAY = date(2026, 12, 1)


def test_save20_takes_twenty_percent_off() -> None:
    promo = validate_code("SAVE20", TODAY)
    assert discount_cents(6000, promo) == 1200


def test_expired_code_is_rejected() -> None:
    with pytest.raises(InvalidPromoCode):
        validate_code("SUMMER50", TODAY)


def test_unknown_code_is_rejected() -> None:
    with pytest.raises(InvalidPromoCode):
        validate_code("NOPE", TODAY)

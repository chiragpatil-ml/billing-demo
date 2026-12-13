from datetime import date

import pytest

from billing.checkout import checkout, quote
from billing.models import PRO
from billing.promotions import InvalidPromoCode

TODAY = date(2026, 12, 1)


def test_quote_shows_the_discount() -> None:
    assert quote(PRO, TODAY, "SAVE20") == 4800


def test_checkout_creates_a_subscription() -> None:
    result = checkout("cus_1", PRO, TODAY)
    assert result.subscription.plan == PRO
    assert result.quoted_total_cents == 6000


def test_checkout_rejects_a_bad_code() -> None:
    with pytest.raises(InvalidPromoCode):
        checkout("cus_1", PRO, TODAY, "NOPE")

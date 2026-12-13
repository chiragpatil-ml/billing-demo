"""Checkout: show the price and create the subscription."""

from dataclasses import dataclass
from datetime import date

from billing.models import Plan, Subscription
from billing.promotions import discount_cents, validate_code


@dataclass(frozen=True)
class CheckoutResult:
    subscription: Subscription
    quoted_total_cents: int


def quote(plan: Plan, today: date, promo_code: str | None = None) -> int:
    """Price shown to the customer on the checkout page."""
    if promo_code is None:
        return plan.price_cents
    promo = validate_code(promo_code, today)
    return plan.price_cents - discount_cents(plan.price_cents, promo)


def checkout(
    customer_id: str,
    plan: Plan,
    today: date,
    promo_code: str | None = None,
) -> CheckoutResult:
    """Check the promo code and create a new subscription."""
    total = quote(plan, today, promo_code)
    subscription = Subscription(
        customer_id=customer_id,
        plan=plan,
        start_date=today,
        promo_code=promo_code,
    )
    return CheckoutResult(subscription, total)

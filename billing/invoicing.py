"""Invoices for new subscriptions and renewals."""

from billing.models import Invoice, InvoiceLine, Subscription
from billing.promotions import discount_cents, validate_code


def build_invoice(subscription: Subscription) -> Invoice:
    """Create the next invoice of a subscription."""
    plan = subscription.plan
    invoice = Invoice(customer_id=subscription.customer_id)
    invoice.lines.append(
        InvoiceLine(f"{plan.name} plan, monthly", plan.price_cents)
    )
    if subscription.invoices_issued == 0 and subscription.promo_code is not None:
        promo = validate_code(subscription.promo_code, subscription.start_date)
        discount = discount_cents(plan.price_cents, promo)
        invoice.lines.append(InvoiceLine(f"Promo code {promo.code}", -discount))
    subscription.invoices_issued += 1
    return invoice

"""Invoices for new subscriptions and renewals."""

from billing.models import Invoice, InvoiceLine, Subscription


def build_invoice(subscription: Subscription) -> Invoice:
    """Create the next invoice of a subscription."""
    plan = subscription.plan
    invoice = Invoice(customer_id=subscription.customer_id)
    invoice.lines.append(
        InvoiceLine(f"{plan.name} plan, monthly", plan.price_cents)
    )
    subscription.invoices_issued += 1
    return invoice

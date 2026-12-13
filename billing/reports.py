"""Numbers for the finance team."""

from billing.models import Invoice
from billing.payments import Payment


def billed_cents(invoices: list[Invoice]) -> int:
    return sum(invoice.total_cents for invoice in invoices)


def collected_cents(payments: list[Payment]) -> int:
    return sum(p.amount_cents for p in payments if p.succeeded)


def failed_customers(payments: list[Payment]) -> list[str]:
    return sorted({p.customer_id for p in payments if not p.succeeded})

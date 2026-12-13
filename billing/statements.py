"""A customer's invoice history."""

from billing.models import Invoice
from billing.money import format_cents


def statement(customer_id: str, invoices: list[Invoice]) -> list[str]:
    own = [i for i in invoices if i.customer_id == customer_id]
    return [
        f"Invoice {number}: {format_cents(invoice.total_cents)}"
        for number, invoice in enumerate(own, 1)
    ]

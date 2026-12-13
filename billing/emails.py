"""Text of the emails we send."""

from billing.customers import Customer
from billing.models import Invoice
from billing.money import format_cents


def receipt_text(customer: Customer, invoice: Invoice) -> str:
    """A receipt that lists every invoice line."""
    lines = [
        f"{line.description}: {format_cents(line.amount_cents)}"
        for line in invoice.lines
    ]
    total = format_cents(invoice.total_cents)
    return "\n".join(
        [f"Hello {customer.name},", "", *lines, "", f"Total: {total}"]
    )

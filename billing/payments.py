"""Charge an invoice through a payment gateway."""

from dataclasses import dataclass
from typing import Protocol

from billing.models import Invoice


class Gateway(Protocol):
    def charge(self, customer_id: str, amount_cents: int) -> bool: ...


@dataclass(frozen=True)
class Payment:
    customer_id: str
    amount_cents: int
    succeeded: bool


def charge_invoice(invoice: Invoice, gateway: Gateway) -> Payment:
    """Charge the invoice total. A free invoice needs no charge."""
    amount = invoice.total_cents
    succeeded = amount <= 0 or gateway.charge(invoice.customer_id, amount)
    return Payment(invoice.customer_id, amount, succeeded)

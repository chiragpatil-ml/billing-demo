"""The full signup flow: customer, checkout, invoice, payment, receipt."""

from dataclasses import dataclass
from datetime import date

from billing.checkout import checkout
from billing.customers import CustomerStore
from billing.emails import receipt_text
from billing.invoicing import build_invoice
from billing.models import Invoice, Plan
from billing.payments import Gateway, Payment, charge_invoice
from billing.subscriptions import SubscriptionStore


@dataclass(frozen=True)
class SignupResult:
    invoice: Invoice
    payment: Payment
    receipt: str


class SignupService:
    def __init__(
        self,
        customers: CustomerStore,
        subscriptions: SubscriptionStore,
        gateway: Gateway,
    ) -> None:
        self.customers = customers
        self.subscriptions = subscriptions
        self.gateway = gateway

    def signup(
        self,
        name: str,
        email: str,
        plan: Plan,
        today: date,
        promo_code: str | None = None,
    ) -> SignupResult:
        """Create the customer and charge the first invoice."""
        customer = self.customers.add(name, email)
        result = checkout(customer.customer_id, plan, today, promo_code)
        self.subscriptions.save(result.subscription)
        invoice = build_invoice(result.subscription)
        payment = charge_invoice(invoice, self.gateway)
        receipt = receipt_text(customer, invoice)
        return SignupResult(invoice, payment, receipt)

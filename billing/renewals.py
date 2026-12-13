"""The daily job that bills subscriptions due today."""

from datetime import date

from billing.invoicing import build_invoice
from billing.payments import Gateway, Payment, charge_invoice
from billing.subscriptions import SubscriptionStore


def run_renewals(
    store: SubscriptionStore, gateway: Gateway, today: date
) -> list[Payment]:
    return [
        charge_invoice(build_invoice(subscription), gateway)
        for subscription in store.due_on(today)
    ]

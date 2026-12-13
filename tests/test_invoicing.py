from datetime import date

from billing.invoicing import build_invoice
from billing.models import PRO, Subscription


def test_invoice_charges_the_plan_price() -> None:
    subscription = Subscription("cus_1", PRO, date(2026, 12, 1))
    assert build_invoice(subscription).total_cents == 6000


def test_each_invoice_is_counted() -> None:
    subscription = Subscription("cus_1", PRO, date(2026, 12, 1))
    build_invoice(subscription)
    build_invoice(subscription)
    assert subscription.invoices_issued == 2

from datetime import date

from billing.customers import CustomerStore
from billing.models import PRO
from billing.renewals import run_renewals
from billing.signup import SignupService
from billing.subscriptions import SubscriptionStore
from tests.fakes import FakeGateway


def test_signup_promo_discounts_only_the_first_invoice() -> None:
    gateway = FakeGateway()
    subscriptions = SubscriptionStore()
    service = SignupService(CustomerStore(), subscriptions, gateway)

    result = service.signup(
        "Asha", "a@example.com", PRO, date(2026, 12, 1), "SAVE20"
    )

    assert result.invoice.total_cents == 4800
    assert gateway.charges == [4800]
    assert "Total: $48.00" in result.receipt

    run_renewals(subscriptions, gateway, date(2027, 1, 1))

    assert gateway.charges == [4800, 6000]

from datetime import date

from billing.customers import CustomerStore
from billing.models import PRO
from billing.signup import SignupService
from billing.subscriptions import SubscriptionStore
from tests.fakes import FakeGateway


def test_signup_charges_the_plan_price() -> None:
    gateway = FakeGateway()
    service = SignupService(CustomerStore(), SubscriptionStore(), gateway)
    result = service.signup("Asha", "a@example.com", PRO, date(2026, 12, 1))
    assert gateway.charges == [6000]
    assert "Total: $60.00" in result.receipt

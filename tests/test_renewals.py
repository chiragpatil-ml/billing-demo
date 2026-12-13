from datetime import date

from billing.models import PRO, Subscription
from billing.renewals import run_renewals
from billing.subscriptions import SubscriptionStore
from tests.fakes import FakeGateway


def test_only_due_subscriptions_are_billed() -> None:
    store = SubscriptionStore()
    store.save(Subscription("cus_1", PRO, date(2026, 11, 5)))
    store.save(Subscription("cus_2", PRO, date(2026, 11, 9)))
    payments = run_renewals(store, FakeGateway(), date(2026, 12, 5))
    assert [p.customer_id for p in payments] == ["cus_1"]

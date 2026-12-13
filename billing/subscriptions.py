"""Stored subscriptions."""

from datetime import date

from billing.models import Subscription


class SubscriptionStore:
    """One active subscription per customer."""

    def __init__(self) -> None:
        self._active: dict[str, Subscription] = {}

    def save(self, subscription: Subscription) -> None:
        self._active[subscription.customer_id] = subscription

    def cancel(self, customer_id: str) -> None:
        self._active.pop(customer_id, None)

    def due_on(self, today: date) -> list[Subscription]:
        """Subscriptions that renew on this day of the month."""
        return [
            item
            for item in self._active.values()
            if item.start_date.day == today.day and item.start_date < today
        ]

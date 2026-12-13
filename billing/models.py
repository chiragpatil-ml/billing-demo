"""Data objects of the subscription billing service."""

from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Plan:
    name: str
    price_cents: int


@dataclass(frozen=True)
class PromoCode:
    code: str
    percent_off: int
    expires_on: date


@dataclass
class Subscription:
    customer_id: str
    plan: Plan
    start_date: date
    promo_code: str | None = None
    invoices_issued: int = 0


@dataclass(frozen=True)
class InvoiceLine:
    description: str
    amount_cents: int


@dataclass
class Invoice:
    customer_id: str
    lines: list[InvoiceLine] = field(default_factory=list)

    @property
    def total_cents(self) -> int:
        return sum(line.amount_cents for line in self.lines)


PRO = Plan(name="Pro", price_cents=6000)
BASIC = Plan(name="Basic", price_cents=3000)

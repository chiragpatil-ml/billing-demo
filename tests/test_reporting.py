from datetime import date

from billing.dunning import next_retry
from billing.export import invoices_to_csv
from billing.models import Invoice, InvoiceLine
from billing.money import format_cents
from billing.reports import billed_cents
from billing.statements import statement

INVOICE = Invoice("cus_1", [InvoiceLine("Pro plan, monthly", 6000)])


def test_money_is_shown_in_dollars() -> None:
    assert format_cents(123456) == "$1,234.56"
    assert format_cents(-1200) == "-$12.00"


def test_reports_statement_and_export_agree() -> None:
    assert billed_cents([INVOICE]) == 6000
    assert statement("cus_1", [INVOICE]) == ["Invoice 1: $60.00"]
    assert "cus_1" in invoices_to_csv([INVOICE])


def test_payment_is_retried_three_times() -> None:
    assert next_retry(date(2026, 12, 1), 1) == date(2026, 12, 2)
    assert next_retry(date(2026, 12, 1), 4) is None

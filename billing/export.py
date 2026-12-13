"""CSV export for the accounting system."""

import csv
import io

from billing.models import Invoice


def invoices_to_csv(invoices: list[Invoice]) -> str:
    """One row per invoice line."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["customer_id", "description", "amount_cents"])
    for invoice in invoices:
        for line in invoice.lines:
            writer.writerow(
                [invoice.customer_id, line.description, line.amount_cents]
            )
    return buffer.getvalue()

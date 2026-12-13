"""What to do after a failed payment."""

from datetime import date, timedelta

RETRY_AFTER_DAYS = (1, 3, 7)


def next_retry(failed_on: date, attempt: int) -> date | None:
    """Date of the next try, or None when we stop trying."""
    if attempt < 1 or attempt > len(RETRY_AFTER_DAYS):
        return None
    return failed_on + timedelta(days=RETRY_AFTER_DAYS[attempt - 1])

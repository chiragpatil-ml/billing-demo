import pytest

from billing.customers import CustomerStore, DuplicateCustomer


def test_email_is_stored_in_lower_case() -> None:
    customer = CustomerStore().add("Asha", "Asha@Example.com")
    assert customer.email == "asha@example.com"


def test_same_email_cannot_sign_up_twice() -> None:
    store = CustomerStore()
    store.add("Asha", "asha@example.com")
    with pytest.raises(DuplicateCustomer):
        store.add("Asha", "ASHA@example.com")

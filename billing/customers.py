"""Customer records."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Customer:
    customer_id: str
    name: str
    email: str


class DuplicateCustomer(ValueError):
    """A customer with this email address already exists."""


class CustomerStore:
    """In-memory customer table."""

    def __init__(self) -> None:
        self._by_id: dict[str, Customer] = {}

    def add(self, name: str, email: str) -> Customer:
        address = email.strip().lower()
        if "@" not in address:
            raise ValueError(f"Invalid email address: {email}")
        if any(c.email == address for c in self._by_id.values()):
            raise DuplicateCustomer(address)
        customer_id = f"cus_{len(self._by_id) + 1}"
        customer = Customer(customer_id, name.strip(), address)
        self._by_id[customer_id] = customer
        return customer

    def get(self, customer_id: str) -> Customer:
        return self._by_id[customer_id]

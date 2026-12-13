class FakeGateway:
    def __init__(self, succeed: bool = True) -> None:
        self.succeed = succeed
        self.charges: list[int] = []

    def charge(self, customer_id: str, amount_cents: int) -> bool:
        self.charges.append(amount_cents)
        return self.succeed

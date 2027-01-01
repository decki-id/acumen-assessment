from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class ClientAccount:
    firm_id: str
    client_reference: str
    current_balance: Decimal


class InMemoryAccountRepository:
    """Small deterministic account store, scoped by firm and client reference."""

    def __init__(self) -> None:
        sample_accounts = (
            ClientAccount(
                firm_id="northbridge-advisory",
                client_reference="clt_7f3a2e",
                current_balance=Decimal("125000.50"),
            ),
            ClientAccount(
                firm_id="northbridge-advisory",
                client_reference="clt_91bd04",
                current_balance=Decimal("48250.00"),
            ),
            ClientAccount(
                firm_id="harbor-capital",
                client_reference="clt_7f3a2e",
                current_balance=Decimal("9300.25"),
            ),
        )
        self._accounts = {
            (account.firm_id, account.client_reference): account
            for account in sample_accounts
        }

    def get_account(self, firm_id: str, client_reference: str) -> ClientAccount | None:
        return self._accounts.get((firm_id, client_reference))


account_repository = InMemoryAccountRepository()

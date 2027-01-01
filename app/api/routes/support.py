from fastapi import APIRouter, HTTPException, status

from app.repositories.in_memory_accounts import account_repository
from app.schemas.support import ClientSupportSummary

router = APIRouter()


@router.get(
    "/firms/{firm_id}/clients/{client_reference}/support-summary",
    response_model=ClientSupportSummary,
    summary="Look up a limited client account summary",
    description=(
        "Returns only the opaque client reference and current balance. "
        "The in-memory example scopes each lookup to the requested firm."
    ),
    responses={status.HTTP_404_NOT_FOUND: {"description": "Client account not found"}},
)
def get_client_support_summary(
    firm_id: str,
    client_reference: str,
) -> ClientSupportSummary:
    account = account_repository.get_account(firm_id, client_reference)
    if account is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client account not found",
        )

    return ClientSupportSummary(
        client_reference=account.client_reference,
        current_balance=account.current_balance,
    )

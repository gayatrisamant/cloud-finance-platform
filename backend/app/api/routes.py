from __future__ import annotations

from fastapi import APIRouter, Depends

from app.services.transactions import TransactionsService

router = APIRouter()


def get_transactions_service() -> TransactionsService:
    raise RuntimeError("TransactionsService dependency not provided")


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/transactions/{account_id}")
async def list_transactions(
    account_id: str, service: TransactionsService = Depends(get_transactions_service)
) -> dict[str, object]:
    transactions = service.get_transactions(account_id)
    return {"account_id": account_id, "transactions": transactions}

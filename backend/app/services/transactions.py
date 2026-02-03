from __future__ import annotations

from typing import Any

from app.db.connection import Database


class TransactionsService:
    def __init__(self, database: Database) -> None:
        self._database = database

    def get_transactions(self, account_id: str) -> list[dict[str, Any]]:
        query = """
            SELECT id, account_id, amount, currency, description, created_at
            FROM transactions
            WHERE account_id = %s
            ORDER BY created_at DESC
        """
        with self._database.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query, (account_id,))
                rows = cursor.fetchall()

        return [
            {
                "id": row[0],
                "account_id": row[1],
                "amount": float(row[2]),
                "currency": row[3],
                "description": row[4],
                "created_at": row[5].isoformat(),
            }
            for row in rows
        ]

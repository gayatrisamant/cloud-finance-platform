from __future__ import annotations

import csv
import io
from datetime import datetime, timedelta
from typing import Iterable

from airflow import DAG
from airflow.operators.python import PythonOperator

DEFAULT_ARGS = {
    "owner": "platform",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=1),
}


def extract_from_s3() -> list[dict[str, str]]:
    import os

    import boto3

    bucket = os.environ.get("CFP_S3_BUCKET", "finance-data")
    key = os.environ.get("CFP_S3_KEY", "transactions/transactions.csv")
    endpoint_url = os.environ.get("CFP_S3_ENDPOINT_URL")

    client = boto3.client("s3", endpoint_url=endpoint_url)
    response = client.get_object(Bucket=bucket, Key=key)
    body = response["Body"].read().decode("utf-8")

    reader = csv.DictReader(io.StringIO(body))
    return [row for row in reader]


def transform(rows: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    transformed: list[dict[str, str]] = []
    for row in rows:
        transformed.append(
            {
                "account_id": row["account_id"].strip(),
                "amount": str(round(float(row["amount"]), 2)),
                "currency": row.get("currency", "USD").strip() or "USD",
                "description": row.get("description", "").strip() or "ETL import",
            }
        )
    return transformed


def load_to_postgres(rows: list[dict[str, str]]) -> None:
    import os

    import psycopg2

    db_host = os.environ.get("CFP_DB_HOST", "localhost")
    db_port = int(os.environ.get("CFP_DB_PORT", "5432"))
    db_name = os.environ.get("CFP_DB_NAME", "finance")
    db_user = os.environ.get("CFP_DB_USER", "finance")
    db_password = os.environ.get("CFP_DB_PASSWORD", "finance")

    dsn = (
        "dbname={name} user={user} password={password} host={host} port={port}"
    ).format(
        name=db_name,
        user=db_user,
        password=db_password,
        host=db_host,
        port=db_port,
    )

    insert_query = """
        INSERT INTO transactions (account_id, amount, currency, description)
        VALUES (%s, %s, %s, %s)
    """

    with psycopg2.connect(dsn) as connection:
        with connection.cursor() as cursor:
            for row in rows:
                cursor.execute(
                    insert_query,
                    (
                        row["account_id"],
                        row["amount"],
                        row["currency"],
                        row["description"],
                    ),
                )
        connection.commit()


def run_etl() -> None:
    extracted = extract_from_s3()
    transformed = transform(extracted)
    load_to_postgres(transformed)


with DAG(
    dag_id="transactions_etl",
    default_args=DEFAULT_ARGS,
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["finance", "etl"],
) as dag:
    PythonOperator(
        task_id="run_transactions_etl",
        python_callable=run_etl,
    )

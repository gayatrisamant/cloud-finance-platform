from __future__ import annotations

import logging
import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic_settings import BaseSettings

from app.api import routes
from app.db.connection import Database, DatabaseConfig
from app.services.transactions import TransactionsService


class Settings(BaseSettings):
    api_name: str = "cloud-finance-platform"
    environment: str = "development"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "finance"
    db_user: str = "finance"
    db_password: str = "finance"
    cors_origins: list[str] = ["*"]

    class Config:
        env_prefix = "CFP_"
        case_sensitive = False


settings = Settings()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("cloud-finance-platform")


database = Database(
    DatabaseConfig(
        host=settings.db_host,
        port=settings.db_port,
        name=settings.db_name,
        user=settings.db_user,
        password=settings.db_password,
    )
)
transactions_service = TransactionsService(database)

app = FastAPI(title=settings.api_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_latency(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start_time) * 1000
    logger.info(
        "request method=%s path=%s status=%s duration_ms=%.2f",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response


app.dependency_overrides[routes.get_transactions_service] = lambda: transactions_service
app.include_router(routes.router)

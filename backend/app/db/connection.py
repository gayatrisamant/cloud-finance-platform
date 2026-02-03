from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from typing import Iterator

import psycopg2


@dataclass(frozen=True)
class DatabaseConfig:
    host: str
    port: int
    name: str
    user: str
    password: str
    connect_timeout: int = 5

    @property
    def dsn(self) -> str:
        return (
            "dbname={name} user={user} password={password} host={host} "
            "port={port} connect_timeout={timeout}"
        ).format(
            name=self.name,
            user=self.user,
            password=self.password,
            host=self.host,
            port=self.port,
            timeout=self.connect_timeout,
        )


class Database:
    def __init__(self, config: DatabaseConfig) -> None:
        self._config = config

    @contextmanager
    def connect(self) -> Iterator[psycopg2.extensions.connection]:
        connection = psycopg2.connect(self._config.dsn)
        try:
            yield connection
        finally:
            connection.close()

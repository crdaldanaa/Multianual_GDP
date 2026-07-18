"""Dependencias inyectables de FastAPI (overrideable en tests)."""

from backend.domain.repositories import GDPRepository
from backend.infrastructure.duckdb_repository import DuckDBGDPRepository


def get_repository() -> GDPRepository:
    """Repositorio por defecto: DuckDB en `config.DUCKDB_PATH`."""
    return DuckDBGDPRepository()

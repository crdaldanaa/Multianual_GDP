"""Interfaz de dominio para acceder al histórico de PIB (sin FastAPI ni DuckDB)."""

from typing import Protocol

from backend.domain.entities import GDPRecord, IngestionMetadata, IngestionRun


class GDPRepository(Protocol):
    """Puerto de acceso a datos que implementa la capa de infraestructura."""

    def get_country_history(self, country_code: str) -> list[GDPRecord]:
        """Histórico multianual de un país (ingesta más reciente)."""
        ...

    def compare_countries(self, country_codes: list[str]) -> list[GDPRecord]:
        """Histórico multianual de varios países, para comparar."""
        ...

    def get_year_series(self, year: int) -> list[GDPRecord]:
        """Tasa de crecimiento de todos los países en un año dado."""
        ...

    def get_last_update(self) -> IngestionMetadata | None:
        """Metadata de la última ingesta, o `None` si la tabla está vacía."""
        ...

    def get_latest_ingestion_run(self) -> IngestionRun | None:
        """Última corrida de ingesta (éxito o falla), o `None` si nunca corrió ninguna."""
        ...

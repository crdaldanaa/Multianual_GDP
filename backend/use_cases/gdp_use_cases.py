"""Casos de uso: orquestan el repositorio de dominio, sin conocer FastAPI ni DuckDB."""

from backend.domain.entities import GDPRecord, IngestionMetadata, IngestionRun
from backend.domain.repositories import GDPRepository


def get_country_history(repository: GDPRepository, country_code: str) -> list[GDPRecord]:
    """Histórico multianual de un país."""
    return repository.get_country_history(country_code.upper())


def compare_countries(repository: GDPRepository, country_codes: list[str]) -> list[GDPRecord]:
    """Histórico multianual de varios países. Requiere al menos 2 códigos."""
    if len(country_codes) < 2:
        raise ValueError('Se necesitan al menos 2 códigos de país para comparar')
    return repository.compare_countries([code.upper() for code in country_codes])


def get_year_series(repository: GDPRepository, year: int) -> list[GDPRecord]:
    """Tasa de crecimiento de todos los países en un año dado."""
    return repository.get_year_series(year)


def get_last_update(repository: GDPRepository) -> IngestionMetadata | None:
    """Metadata de la última ingesta disponible."""
    return repository.get_last_update()


def get_ingestion_metrics(repository: GDPRepository) -> IngestionRun | None:
    """Última corrida de ingesta, para exponer como métricas."""
    return repository.get_latest_ingestion_run()

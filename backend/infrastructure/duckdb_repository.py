"""Implementación concreta de GDPRepository usando DuckDB."""

from src.gdp_pipeline.config import DUCKDB_PATH
from src.gdp_pipeline.persistence import get_connection

from backend.domain.entities import GDPRecord, IngestionMetadata

_LATEST_SNAPSHOT = '(SELECT MAX(loaded_at) FROM gdp_growth)'


def _row_to_record(row: tuple) -> GDPRecord:
    country_name, country_code, year, growth_rate = row
    return GDPRecord(
        country_name=country_name,
        country_code=country_code,
        year=year,
        growth_rate=growth_rate,
    )


class DuckDBGDPRepository:
    """Repositorio de solo lectura sobre la tabla `gdp_growth`."""

    def __init__(self, db_path: str = DUCKDB_PATH) -> None:
        self._db_path = db_path

    def get_country_history(self, country_code: str) -> list[GDPRecord]:
        conn = get_connection(self._db_path)
        try:
            rows = conn.execute(
                f"""
                SELECT country_name, country_code, year, growth_rate
                FROM gdp_growth
                WHERE loaded_at = {_LATEST_SNAPSHOT} AND country_code = ?
                ORDER BY year
                """,
                [country_code],
            ).fetchall()
        finally:
            conn.close()
        return [_row_to_record(row) for row in rows]

    def compare_countries(self, country_codes: list[str]) -> list[GDPRecord]:
        conn = get_connection(self._db_path)
        placeholders = ', '.join('?' for _ in country_codes)
        try:
            rows = conn.execute(
                f"""
                SELECT country_name, country_code, year, growth_rate
                FROM gdp_growth
                WHERE loaded_at = {_LATEST_SNAPSHOT} AND country_code IN ({placeholders})
                ORDER BY country_code, year
                """,
                country_codes,
            ).fetchall()
        finally:
            conn.close()
        return [_row_to_record(row) for row in rows]

    def get_year_series(self, year: int) -> list[GDPRecord]:
        conn = get_connection(self._db_path)
        try:
            rows = conn.execute(
                f"""
                SELECT country_name, country_code, year, growth_rate
                FROM gdp_growth
                WHERE loaded_at = {_LATEST_SNAPSHOT} AND year = ?
                ORDER BY country_code
                """,
                [year],
            ).fetchall()
        finally:
            conn.close()
        return [_row_to_record(row) for row in rows]

    def get_last_update(self) -> IngestionMetadata | None:
        conn = get_connection(self._db_path)
        try:
            row = conn.execute(
                f"""
                SELECT source, loaded_at, COUNT(DISTINCT country_code), COUNT(*)
                FROM gdp_growth
                WHERE loaded_at = {_LATEST_SNAPSHOT}
                GROUP BY source, loaded_at
                """
            ).fetchone()
        finally:
            conn.close()
        if row is None:
            return None
        source, loaded_at, country_count, row_count = row
        return IngestionMetadata(
            source=source,
            loaded_at=loaded_at,
            country_count=country_count,
            row_count=row_count,
        )

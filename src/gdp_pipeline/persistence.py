"""Capa de persistencia analítica (DuckDB) para el histórico de PIB.

Evaluación Postgres vs. DuckDB (Fase 2 del roadmap, sin implementar Postgres
todavía — falta la infra de Docker de Fase 5): DuckDB es el motor analítico
local para este histórico multianual (lecturas pesadas, sin concurrencia de
escritura). PostgreSQL, cuando exista, alojaría el estado transaccional de la
aplicación (usuarios, configuración, metadata de cargas) — no los datos de
PIB en sí.
"""

import logging
from datetime import datetime

import duckdb

from src.gdp_pipeline.config import DUCKDB_PATH
from src.gdp_pipeline.models import GDPRecord

logger = logging.getLogger(__name__)


def get_connection(db_path: str = DUCKDB_PATH) -> duckdb.DuckDBPyConnection:
    """Abre (o crea) el archivo DuckDB en `db_path`."""
    return duckdb.connect(db_path)


def ensure_schema(conn: duckdb.DuckDBPyConnection) -> None:
    """Crea la tabla `gdp_growth` si todavía no existe."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS gdp_growth (
            country_name VARCHAR NOT NULL,
            country_code VARCHAR(3) NOT NULL,
            year INTEGER NOT NULL,
            growth_rate DOUBLE,
            source VARCHAR NOT NULL,
            loaded_at TIMESTAMP NOT NULL
        )
        """
    )


def insert_records(
    conn: duckdb.DuckDBPyConnection,
    records: list[GDPRecord],
    source: str,
    loaded_at: datetime,
) -> int:
    """Inserta cada `GDPRecord` como una nueva fila (nunca sobrescribe)."""
    rows = [
        (r.country_name, r.country_code, r.year, r.growth_rate, source, loaded_at)
        for r in records
    ]
    conn.executemany(
        """
        INSERT INTO gdp_growth
            (country_name, country_code, year, growth_rate, source, loaded_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        rows,
    )
    logger.info('Insertadas %d filas en gdp_growth (source=%s, loaded_at=%s)', len(rows), source, loaded_at)
    return len(rows)


def get_previous_country_count(conn: duckdb.DuckDBPyConnection) -> int | None:
    """Cantidad de países de la última ingesta ya persistida, o `None` si la tabla está vacía."""
    row = conn.execute(
        """
        SELECT COUNT(DISTINCT country_code)
        FROM gdp_growth
        WHERE loaded_at = (SELECT MAX(loaded_at) FROM gdp_growth)
        """
    ).fetchone()
    count = row[0] if row else 0
    return count or None

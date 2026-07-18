"""Orquesta la ingesta incremental del histórico de PIB en DuckDB."""

import logging
from datetime import datetime

from src.gdp_pipeline.config import (
    DATA_SOURCE_LABEL,
    DUCKDB_PATH,
    HISTORIC_PIB_GLOB,
    METADATA_GLOB,
)
from src.gdp_pipeline.data_cleaning import clean_nan_countries, filter_aggregates, to_long_format
from src.gdp_pipeline.data_loading import load_country_metadata, load_data
from src.gdp_pipeline.models import to_gdp_records
from src.gdp_pipeline.persistence import ensure_schema, get_connection, insert_records

logger = logging.getLogger(__name__)


def run_ingestion(db_path: str = DUCKDB_PATH) -> int:
    """Carga, valida y persiste en DuckDB la descarga más reciente del PIB."""
    data = clean_nan_countries(load_data(HISTORIC_PIB_GLOB))
    metadata = load_country_metadata(METADATA_GLOB)
    data = filter_aggregates(data, metadata)
    df_long = to_long_format(data)
    records = to_gdp_records(df_long)

    conn = get_connection(db_path)
    try:
        ensure_schema(conn)
        inserted = insert_records(conn, records, source=DATA_SOURCE_LABEL, loaded_at=datetime.now())
    finally:
        conn.close()

    logger.info('Ingesta completa: %d filas insertadas en %s', inserted, db_path)
    return inserted

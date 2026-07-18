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
from src.gdp_pipeline.persistence import (
    ensure_schema,
    get_connection,
    get_previous_country_count,
    insert_records,
)
from src.gdp_pipeline.quality import check_country_count, check_expected_columns, check_value_range

logger = logging.getLogger(__name__)


def run_ingestion(db_path: str = DUCKDB_PATH) -> int:
    """Carga, valida y persiste en DuckDB la descarga más reciente del PIB."""
    raw_data = load_data(HISTORIC_PIB_GLOB)
    for warning in check_expected_columns(raw_data):
        logger.warning(warning)

    data = clean_nan_countries(raw_data)
    metadata = load_country_metadata(METADATA_GLOB)
    data = filter_aggregates(data, metadata)
    df_long = to_long_format(data)

    for warning in check_value_range(df_long):
        logger.warning(warning)

    records = to_gdp_records(df_long)

    conn = get_connection(db_path)
    try:
        ensure_schema(conn)
        previous_count = get_previous_country_count(conn)
        drop_warning = check_country_count(data['Country Code'].nunique(), previous_count)
        if drop_warning:
            logger.warning(drop_warning)
        inserted = insert_records(conn, records, source=DATA_SOURCE_LABEL, loaded_at=datetime.now())
    finally:
        conn.close()

    logger.info('Ingesta completa: %d filas insertadas en %s', inserted, db_path)
    return inserted

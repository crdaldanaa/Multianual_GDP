"""Orquesta la ingesta incremental del histórico de PIB en DuckDB."""

import logging
import time
from datetime import datetime

from src.gdp_pipeline.config import (
    DATA_SOURCE_LABEL,
    DUCKDB_PATH,
    HISTORIC_PIB_GLOB,
    METADATA_GLOB,
)
from src.gdp_pipeline.data_cleaning import clean_nan_countries, filter_aggregates, to_long_format
from src.gdp_pipeline.data_loading import load_country_metadata, load_data
from src.gdp_pipeline.models import IngestionRun, to_gdp_records
from src.gdp_pipeline.persistence import (
    ensure_metrics_schema,
    ensure_schema,
    get_connection,
    get_previous_country_count,
    insert_records,
    record_ingestion_run,
)
from src.gdp_pipeline.quality import check_country_count, check_expected_columns, check_value_range

logger = logging.getLogger(__name__)


def run_ingestion(db_path: str = DUCKDB_PATH) -> int:
    """Carga, valida y persiste en DuckDB la descarga más reciente del PIB.

    Cada corrida (éxito o falla) queda registrada en `ingestion_runs`, que
    expone el backend como métricas (`/metrics/ingestion`).
    """
    started_at = datetime.now()
    start = time.monotonic()
    conn = get_connection(db_path)
    try:
        ensure_schema(conn)
        ensure_metrics_schema(conn)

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
        previous_count = get_previous_country_count(conn)
        country_count = int(data['Country Code'].nunique())
        year_count = int(df_long['Year'].nunique())
        drop_warning = check_country_count(country_count, previous_count)
        if drop_warning:
            logger.warning(drop_warning)

        inserted = insert_records(conn, records, source=DATA_SOURCE_LABEL, loaded_at=started_at)
    except Exception as exc:
        record_ingestion_run(
            conn,
            IngestionRun(
                started_at=started_at,
                finished_at=datetime.now(),
                duration_seconds=time.monotonic() - start,
                success=False,
                error_message=str(exc),
            ),
        )
        logger.error('Ingesta falló: %s', exc, exc_info=exc)
        raise
    else:
        record_ingestion_run(
            conn,
            IngestionRun(
                started_at=started_at,
                finished_at=datetime.now(),
                duration_seconds=time.monotonic() - start,
                rows_inserted=inserted,
                country_count=country_count,
                year_count=year_count,
                success=True,
            ),
        )
    finally:
        conn.close()

    logger.info('Ingesta completa: %d filas insertadas en %s', inserted, db_path)
    return inserted

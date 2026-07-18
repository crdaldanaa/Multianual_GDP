"""Tests de src.gdp_pipeline.persistence."""

from datetime import datetime

from src.gdp_pipeline.models import GDPRecord, IngestionRun
from src.gdp_pipeline.persistence import (
    ensure_metrics_schema,
    ensure_schema,
    get_connection,
    get_latest_ingestion_run,
    insert_records,
    record_ingestion_run,
)


def test_ensure_schema_crea_la_tabla():
    conn = get_connection(':memory:')
    ensure_schema(conn)

    tables = conn.execute("SELECT table_name FROM information_schema.tables").fetchall()

    assert ('gdp_growth',) in tables


def test_insert_records_inserta_y_es_consultable():
    conn = get_connection(':memory:')
    ensure_schema(conn)
    records = [GDPRecord(country_name='Wonderland', country_code='WON', year=2020, growth_rate=1.5)]

    inserted = insert_records(conn, records, source='Test Source', loaded_at=datetime(2026, 1, 1))

    assert inserted == 1
    row = conn.execute('SELECT country_code, year, growth_rate, source FROM gdp_growth').fetchone()
    assert row == ('WON', 2020, 1.5, 'Test Source')


def test_insert_records_no_sobrescribe_versiones_anteriores():
    conn = get_connection(':memory:')
    ensure_schema(conn)
    record = GDPRecord(country_name='Wonderland', country_code='WON', year=2020, growth_rate=1.5)

    insert_records(conn, [record], source='Test Source', loaded_at=datetime(2026, 1, 1))
    insert_records(conn, [record], source='Test Source', loaded_at=datetime(2026, 2, 1))

    count = conn.execute('SELECT COUNT(*) FROM gdp_growth').fetchone()[0]
    loaded_ats = conn.execute('SELECT DISTINCT loaded_at FROM gdp_growth').fetchall()

    assert count == 2
    assert len(loaded_ats) == 2


def test_get_latest_ingestion_run_sin_tabla_devuelve_none():
    conn = get_connection(':memory:')

    assert get_latest_ingestion_run(conn) is None


def test_ensure_metrics_schema_crea_la_tabla():
    conn = get_connection(':memory:')
    ensure_metrics_schema(conn)

    tables = conn.execute('SELECT table_name FROM information_schema.tables').fetchall()

    assert ('ingestion_runs',) in tables


def test_record_and_get_latest_ingestion_run():
    conn = get_connection(':memory:')
    ensure_metrics_schema(conn)
    run = IngestionRun(
        started_at=datetime(2026, 1, 1, 10, 0, 0),
        finished_at=datetime(2026, 1, 1, 10, 0, 5),
        duration_seconds=5.0,
        rows_inserted=100,
        country_count=10,
        year_count=10,
        success=True,
    )

    record_ingestion_run(conn, run)
    latest = get_latest_ingestion_run(conn)

    assert latest is not None
    assert latest.success is True
    assert latest.rows_inserted == 100
    assert latest.country_count == 10


def test_get_latest_ingestion_run_devuelve_la_mas_reciente():
    conn = get_connection(':memory:')
    ensure_metrics_schema(conn)
    older = IngestionRun(started_at=datetime(2026, 1, 1), success=True)
    newer = IngestionRun(started_at=datetime(2026, 2, 1), success=False, error_message='boom')

    record_ingestion_run(conn, older)
    record_ingestion_run(conn, newer)
    latest = get_latest_ingestion_run(conn)

    assert latest is not None
    assert latest.success is False
    assert latest.error_message == 'boom'

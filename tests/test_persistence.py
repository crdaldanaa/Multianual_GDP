"""Tests de src.gdp_pipeline.persistence."""

from datetime import datetime

from src.gdp_pipeline.models import GDPRecord
from src.gdp_pipeline.persistence import ensure_schema, get_connection, insert_records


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

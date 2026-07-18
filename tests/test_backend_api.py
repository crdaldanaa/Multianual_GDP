"""Tests de integración de la API contra un DuckDB de prueba."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from backend.api.app import app
from backend.api.dependencies import get_repository
from backend.infrastructure.duckdb_repository import DuckDBGDPRepository
from src.gdp_pipeline.models import GDPRecord
from src.gdp_pipeline.persistence import ensure_schema, get_connection, insert_records


@pytest.fixture
def client(tmp_path):
    db_path = str(tmp_path / 'gdp.duckdb')
    conn = get_connection(db_path)
    ensure_schema(conn)
    records = [
        GDPRecord(country_name='Wonderland', country_code='WON', year=2020, growth_rate=1.0),
        GDPRecord(country_name='Wonderland', country_code='WON', year=2021, growth_rate=2.0),
        GDPRecord(country_name='Fairyland', country_code='FAI', year=2020, growth_rate=3.0),
        GDPRecord(country_name='Fairyland', country_code='FAI', year=2021, growth_rate=4.0),
    ]
    insert_records(conn, records, source='Test Source', loaded_at=datetime(2026, 1, 1))
    conn.close()

    app.dependency_overrides[get_repository] = lambda: DuckDBGDPRepository(db_path)
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_country_history_devuelve_el_historico_esperado(client):
    response = client.get('/countries/WON')

    assert response.status_code == 200
    body = response.json()
    assert body['country_code'] == 'WON'
    assert [h['year'] for h in body['history']] == [2020, 2021]


def test_country_history_404_si_no_hay_datos(client):
    response = client.get('/countries/XXX')

    assert response.status_code == 404


def test_compare_countries_devuelve_ambos_paises(client):
    response = client.get('/countries/compare', params={'codes': ['WON', 'FAI']})

    assert response.status_code == 200
    codes = {c['country_code'] for c in response.json()['countries']}
    assert codes == {'WON', 'FAI'}


def test_compare_countries_400_con_un_solo_codigo(client):
    response = client.get('/countries/compare', params={'codes': ['WON']})

    assert response.status_code == 400


def test_year_series_devuelve_la_serie_esperada(client):
    response = client.get('/years/2020')

    assert response.status_code == 200
    codes = {c['country_code'] for c in response.json()['countries']}
    assert codes == {'WON', 'FAI'}


def test_year_series_404_si_no_hay_datos(client):
    response = client.get('/years/1999')

    assert response.status_code == 404


def test_metadata_devuelve_source_y_conteos(client):
    response = client.get('/metadata')

    assert response.status_code == 200
    body = response.json()
    assert body['source'] == 'Test Source'
    assert body['country_count'] == 2
    assert body['row_count'] == 4


def test_openapi_docs_disponibles(client):
    response = client.get('/openapi.json')

    assert response.status_code == 200


def test_country_code_con_formato_invalido_devuelve_422(client):
    response = client.get('/countries/1')

    assert response.status_code == 422


@pytest.fixture
def fresh_client(tmp_path):
    """DB DuckDB recién creada, sin `ensure_schema` corrido (deploy nuevo)."""
    db_path = str(tmp_path / 'fresh.duckdb')
    app.dependency_overrides[get_repository] = lambda: DuckDBGDPRepository(db_path)
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_db_fresca_devuelve_404_limpio_en_vez_de_500(fresh_client):
    assert fresh_client.get('/countries/WON').status_code == 404
    assert fresh_client.get('/countries/compare', params={'codes': ['WON', 'FAI']}).status_code == 404
    assert fresh_client.get('/years/2020').status_code == 404
    assert fresh_client.get('/metadata').status_code == 404

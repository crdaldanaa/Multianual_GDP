"""Tests de los endpoints de métricas Prometheus (/metrics, /metrics/ingestion)."""

from datetime import datetime

from fastapi.testclient import TestClient

from backend.api.app import app
from backend.api.dependencies import get_repository
from backend.infrastructure.duckdb_repository import DuckDBGDPRepository
from src.gdp_pipeline.models import IngestionRun
from src.gdp_pipeline.persistence import ensure_metrics_schema, get_connection, record_ingestion_run


def test_metrics_expone_conteo_de_requests_http(tmp_path):
    db_path = str(tmp_path / 'gdp.duckdb')
    app.dependency_overrides[get_repository] = lambda: DuckDBGDPRepository(db_path)
    client = TestClient(app)

    client.get('/countries/WON')  # genera al menos un request contabilizado
    response = client.get('/metrics')

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert 'text/plain' in response.headers['content-type']
    assert 'http_requests_total' in response.text


def test_metrics_ingestion_sin_corridas_devuelve_ceros(tmp_path):
    db_path = str(tmp_path / 'gdp.duckdb')
    app.dependency_overrides[get_repository] = lambda: DuckDBGDPRepository(db_path)
    client = TestClient(app)

    response = client.get('/metrics/ingestion')

    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert 'ingestion_last_success 0' in response.text


def test_metrics_ingestion_refleja_la_ultima_corrida(tmp_path):
    db_path = str(tmp_path / 'gdp.duckdb')
    conn = get_connection(db_path)
    ensure_metrics_schema(conn)
    record_ingestion_run(
        conn,
        IngestionRun(
            started_at=datetime(2026, 1, 1),
            duration_seconds=2.5,
            rows_inserted=100,
            country_count=42,
            year_count=11,
            success=True,
        ),
    )
    conn.close()

    app.dependency_overrides[get_repository] = lambda: DuckDBGDPRepository(db_path)
    client = TestClient(app)
    response = client.get('/metrics/ingestion')
    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert 'ingestion_last_success 1' in response.text
    assert 'ingestion_last_country_count 42' in response.text
    assert 'ingestion_last_year_count 11' in response.text

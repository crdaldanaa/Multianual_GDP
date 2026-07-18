"""Métricas Prometheus: HTTP (automáticas) + negocio (última ingesta)."""

import time
from collections.abc import Awaitable, Callable

from fastapi import Depends, FastAPI, Request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from starlette.responses import Response

from backend.api.dependencies import get_repository
from backend.domain.entities import IngestionRun
from backend.domain.repositories import GDPRepository
from backend.use_cases import gdp_use_cases

REQUEST_COUNT = Counter(
    'http_requests_total', 'Total de requests HTTP', ['method', 'path', 'status_code']
)
REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds', 'Duración de requests HTTP', ['method', 'path']
)


def render_ingestion_metrics(run: IngestionRun | None) -> str:
    """Formatea el último `IngestionRun` como texto de exposición Prometheus."""
    success = 1 if run and run.success else 0
    duration = run.duration_seconds if run and run.duration_seconds is not None else 0
    country_count = run.country_count if run and run.country_count is not None else 0
    year_count = run.year_count if run and run.year_count is not None else 0
    lines = [
        '# HELP ingestion_last_success 1 si la última ingesta terminó bien, 0 si falló o nunca corrió',
        '# TYPE ingestion_last_success gauge',
        f'ingestion_last_success {success}',
        '# HELP ingestion_last_duration_seconds Duración en segundos de la última ingesta',
        '# TYPE ingestion_last_duration_seconds gauge',
        f'ingestion_last_duration_seconds {duration}',
        '# HELP ingestion_last_country_count Países cubiertos por la última ingesta',
        '# TYPE ingestion_last_country_count gauge',
        f'ingestion_last_country_count {country_count}',
        '# HELP ingestion_last_year_count Años cubiertos por la última ingesta',
        '# TYPE ingestion_last_year_count gauge',
        f'ingestion_last_year_count {year_count}',
    ]
    return '\n'.join(lines) + '\n'


def setup_metrics(app: FastAPI) -> None:
    """Registra el middleware de métricas HTTP y las rutas `/metrics*`."""

    @app.middleware('http')
    async def _record_http_metrics(
        request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        start = time.monotonic()
        response = await call_next(request)
        path = request.url.path
        REQUEST_LATENCY.labels(request.method, path).observe(time.monotonic() - start)
        REQUEST_COUNT.labels(request.method, path, response.status_code).inc()
        return response

    @app.get('/metrics', include_in_schema=False)
    def get_http_metrics() -> Response:
        return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

    @app.get('/metrics/ingestion', include_in_schema=False)
    def get_ingestion_metrics_route(repository: GDPRepository = Depends(get_repository)) -> Response:
        run = gdp_use_cases.get_ingestion_metrics(repository)
        return Response(render_ingestion_metrics(run), media_type=CONTENT_TYPE_LATEST)

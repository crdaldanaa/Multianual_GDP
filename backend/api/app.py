"""Aplicación FastAPI: expone el histórico de PIB multianual vía API REST."""

import logging
import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.api.metrics import setup_metrics
from backend.api.routes import router
from src.gdp_pipeline.logging_config import configure_logging

configure_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title='PIB Multianual API',
    description='API de revisión multianual de la tasa de cambio del PIB por país.',
)

# Origen(es) del frontend permitidos, separados por coma. Default cubre el
# dev server de Vite; docker-compose (Fase 5) le pasa además el puerto del
# frontend dockerizado. Endurecer para un despliegue público real (orígenes
# concretos, sin comodines de headers) queda a criterio de quien despliegue.
_allowed_origins = os.environ.get('CORS_ALLOWED_ORIGINS', 'http://localhost:5173').split(',')
app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins,
    allow_methods=['GET'],
    allow_headers=['*'],
)


@app.exception_handler(Exception)
async def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
    """Loguea cualquier error no manejado y devuelve una respuesta consistente, sin traceback."""
    logger.error('Error no manejado en %s: %s', request.url.path, exc, exc_info=exc)
    return JSONResponse(status_code=500, content={'detail': 'Internal server error'})


setup_metrics(app)
app.include_router(router)

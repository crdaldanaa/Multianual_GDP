"""Aplicación FastAPI: expone el histórico de PIB multianual vía API REST."""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes import router

app = FastAPI(
    title='PIB Multianual API',
    description='API de revisión multianual de la tasa de cambio del PIB por país.',
)

# Origen(es) del frontend permitidos, separados por coma. Default cubre el
# dev server de Vite; docker-compose (Fase 5) le pasa además el puerto del
# frontend dockerizado. El hardening de CORS para producción real (más
# restrictivo, sin defaults abiertos) sigue siendo tema de Fase 6.
_allowed_origins = os.environ.get('CORS_ALLOWED_ORIGINS', 'http://localhost:5173').split(',')
app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins,
    allow_methods=['GET'],
    allow_headers=['*'],
)

app.include_router(router)

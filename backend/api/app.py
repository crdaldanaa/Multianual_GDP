"""Aplicación FastAPI: expone el histórico de PIB multianual vía API REST."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes import router

app = FastAPI(
    title='PIB Multianual API',
    description='API de revisión multianual de la tasa de cambio del PIB por país.',
)

# Origen del dev server de Vite (frontend/). El hardening de CORS para
# producción (orígenes configurables, etc.) es tema de Fase 6.
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173'],
    allow_methods=['GET'],
    allow_headers=['*'],
)

app.include_router(router)

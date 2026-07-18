"""Aplicación FastAPI: expone el histórico de PIB multianual vía API REST."""

from fastapi import FastAPI

from backend.api.routes import router

app = FastAPI(
    title='PIB Multianual API',
    description='API de revisión multianual de la tasa de cambio del PIB por país.',
)
app.include_router(router)

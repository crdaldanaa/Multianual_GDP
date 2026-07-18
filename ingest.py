"""Entrypoint: carga la descarga más reciente del PIB en DuckDB."""

from src.gdp_pipeline.ingestion import run_ingestion
from src.gdp_pipeline.logging_config import configure_logging

if __name__ == '__main__':
    configure_logging()
    run_ingestion()

"""Entrypoint: carga la descarga más reciente del PIB en DuckDB."""

import logging

from src.gdp_pipeline.ingestion import run_ingestion

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s: %(message)s')
    run_ingestion()

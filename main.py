"""Entrypoint del pipeline: genera el mapa choropleth de PIB multianual."""

from src.gdp_pipeline.logging_config import configure_logging
from src.gdp_pipeline.pipeline import run

if __name__ == '__main__':
    configure_logging()
    fig = run()
    fig.show()

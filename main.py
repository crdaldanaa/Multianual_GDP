"""Entrypoint del pipeline: genera el mapa choropleth de PIB multianual."""

import logging

from src.gdp_pipeline.pipeline import run

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s: %(message)s')
    fig = run()
    fig.show()

"""Orquesta el pipeline completo: cargar -> limpiar -> transformar -> graficar."""

import logging

import plotly.graph_objects as go

from src.gdp_pipeline.config import HISTORIC_PIB_GLOB, METADATA_GLOB
from src.gdp_pipeline.data_cleaning import clean_nan_countries, filter_aggregates, to_long_format
from src.gdp_pipeline.data_loading import load_country_metadata, load_data
from src.gdp_pipeline.visualization import chloroleptic_map

logger = logging.getLogger(__name__)


def run() -> go.Figure:
    """Ejecuta el pipeline y devuelve la figura del choropleth generado."""
    data = clean_nan_countries(load_data(HISTORIC_PIB_GLOB))
    metadata = load_country_metadata(METADATA_GLOB)
    data = filter_aggregates(data, metadata)
    df_long = to_long_format(data)
    logger.info('Generando mapa con %d países', data['Country Code'].nunique())
    return chloroleptic_map(df_long)

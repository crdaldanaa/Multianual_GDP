"""Limpieza y transformación del histórico de PIB (formato ancho -> largo)."""

import logging

import pandas as pd

from src.gdp_pipeline.config import AGGREGATE_INCOME_GROUP

logger = logging.getLogger(__name__)


def clean_nan_countries(df: pd.DataFrame) -> pd.DataFrame:
    """Descarta filas sin nombre de país."""
    return df.dropna(subset=['Country Name'])


def filter_aggregates(df: pd.DataFrame, metadata: pd.DataFrame) -> pd.DataFrame:
    """Descarta agregados regionales (p. ej. 'Zona del Euro') usando la metadata."""
    merged = df.merge(metadata, on='Country Code', how='left')
    real_countries = merged[merged['Income_Group'] != AGGREGATE_INCOME_GROUP]
    dropped = len(merged) - len(real_countries)
    logger.info('Filtrados %d agregados regionales, quedan %d países', dropped, len(real_countries))
    return real_countries.drop(columns=['Income_Group'])


def to_long_format(df: pd.DataFrame) -> pd.DataFrame:
    """Convierte el DataFrame ancho (una columna por año) a formato largo."""
    df_long = pd.melt(
        df,
        id_vars=['Country Name', 'Country Code'],
        var_name='Year',
        value_name='Change Rate GDP',
    )
    df_long['Year'] = df_long['Year'].astype(str)
    return df_long.sort_values(by='Year')

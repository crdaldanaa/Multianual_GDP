"""Carga de los CSV del Banco Mundial (histórico de PIB y metadata de países)."""

import glob
import logging
from typing import Any

import pandas as pd

from src.gdp_pipeline.config import YEARS_TO_KEEP

logger = logging.getLogger(__name__)


def _latest_file(path: str) -> str:
    """Devuelve el archivo más reciente que matchea `path` (orden lexicográfico)."""
    files = glob.glob(path)
    if not files:
        raise FileNotFoundError(f'No se encontraron archivos en: {path}')
    return sorted(files, reverse=True)[0]


def _year_columns(columns: list[str]) -> list[str]:
    """Filtra, de una lista de columnas, las que son un año de 4 dígitos."""
    return [c for c in columns if c.strip().isdigit() and len(c.strip()) == 4]


def _read_csv(file_path: str, **kwargs: Any) -> pd.DataFrame:
    """Wrapper de `pd.read_csv` con mensaje claro si el archivo está vacío."""
    try:
        return pd.read_csv(file_path, **kwargs)
    except pd.errors.EmptyDataError as exc:
        raise pd.errors.EmptyDataError(f'El archivo está vacío: {file_path}') from exc


def load_data(path: str) -> pd.DataFrame:
    """Carga el histórico de PIB y devuelve país + los últimos `YEARS_TO_KEEP` años."""
    file_path = _latest_file(path)
    logger.info('Cargando histórico de PIB desde %s', file_path)
    raw_data = _read_csv(file_path, header=2)
    recent_years = _year_columns(raw_data.columns)[-YEARS_TO_KEEP:]
    return raw_data[['Country Name', 'Country Code'] + recent_years]


def load_country_metadata(path: str) -> pd.DataFrame:
    """Carga la metadata de países (código ISO-3 y grupo de ingreso)."""
    file_path = _latest_file(path)
    logger.info('Cargando metadata de países desde %s', file_path)
    return _read_csv(file_path)[['Country Code', 'Income_Group']]

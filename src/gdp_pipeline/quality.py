"""Checks de calidad de datos post-ingesta: nunca bloquean, solo advierten."""

import pandas as pd

EXPECTED_BASE_COLUMNS = ('Country Name', 'Country Code')
DEFAULT_MIN_GROWTH_RATE = -50.0
DEFAULT_MAX_GROWTH_RATE = 50.0
DEFAULT_MAX_COUNTRY_DROP_RATIO = 0.1


def check_expected_columns(df: pd.DataFrame) -> list[str]:
    """Detecta si el CSV del Banco Mundial cambió de formato."""
    warnings = []
    missing = [c for c in EXPECTED_BASE_COLUMNS if c not in df.columns]
    if missing:
        warnings.append(f'Faltan columnas esperadas del CSV: {missing}')
    year_columns = [c for c in df.columns if c not in EXPECTED_BASE_COLUMNS]
    if not year_columns:
        warnings.append('No se detectaron columnas de año en el CSV cargado')
    return warnings


def check_value_range(
    df_long: pd.DataFrame,
    min_rate: float = DEFAULT_MIN_GROWTH_RATE,
    max_rate: float = DEFAULT_MAX_GROWTH_RATE,
) -> list[str]:
    """Marca tasas de crecimiento fuera de un rango razonable."""
    rates = df_long['Change Rate GDP']
    out_of_range = df_long[(rates < min_rate) | (rates > max_rate)]
    if out_of_range.empty:
        return []
    codes = sorted(out_of_range['Country Code'].unique().tolist())
    return [f'{len(out_of_range)} valores fuera de rango esperado [{min_rate}, {max_rate}]: {codes}']


def check_country_count(
    new_count: int,
    previous_count: int | None,
    max_drop_ratio: float = DEFAULT_MAX_COUNTRY_DROP_RATIO,
) -> str | None:
    """Avisa si la cantidad de países cayó mucho respecto a la ingesta anterior."""
    if not previous_count:
        return None
    drop_ratio = (previous_count - new_count) / previous_count
    if drop_ratio > max_drop_ratio:
        return f'Bajó de {previous_count} a {new_count} países (-{drop_ratio:.0%})'
    return None

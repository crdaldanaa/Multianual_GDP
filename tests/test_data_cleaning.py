"""Tests de src.gdp_pipeline.data_cleaning."""

import pandas as pd

from src.gdp_pipeline.data_cleaning import clean_nan_countries, filter_aggregates, to_long_format


def test_clean_nan_countries_descarta_filas_sin_pais():
    df = pd.DataFrame({
        'Country Name': ['Wonderland', None],
        'Country Code': ['WON', 'XXX'],
        '2020': [1.0, 2.0],
    })

    result = clean_nan_countries(df)

    assert list(result['Country Name']) == ['Wonderland']


def test_filter_aggregates_descarta_agregados_regionales():
    df = pd.DataFrame({
        'Country Name': ['Wonderland', 'Euro area'],
        'Country Code': ['WON', 'EMU'],
        '2020': [1.0, 2.0],
    })
    metadata = pd.DataFrame({
        'Country Code': ['WON', 'EMU'],
        'Income_Group': ['High income', 'Agregados'],
    })

    result = filter_aggregates(df, metadata)

    assert list(result['Country Code']) == ['WON']
    assert 'Income_Group' not in result.columns


def test_to_long_format_transforma_y_ordena_por_anio():
    df = pd.DataFrame({
        'Country Name': ['Wonderland'],
        'Country Code': ['WON'],
        '2021': [2.0],
        '2020': [1.0],
    })

    df_long = to_long_format(df)

    assert list(df_long.columns) == ['Country Name', 'Country Code', 'Year', 'Change Rate GDP']
    assert list(df_long['Year']) == ['2020', '2021']
    assert list(df_long['Change Rate GDP']) == [1.0, 2.0]

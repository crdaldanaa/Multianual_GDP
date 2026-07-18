"""Tests de src.gdp_pipeline.quality."""

import pandas as pd

from src.gdp_pipeline.quality import check_country_count, check_expected_columns, check_value_range


def test_check_expected_columns_ok():
    df = pd.DataFrame({'Country Name': ['Wonderland'], 'Country Code': ['WON'], '2020': [1.0]})

    assert check_expected_columns(df) == []


def test_check_expected_columns_detecta_columnas_faltantes():
    df = pd.DataFrame({'Country Code': ['WON'], '2020': [1.0]})

    warnings = check_expected_columns(df)

    assert any('Country Name' in w for w in warnings)


def test_check_expected_columns_detecta_ausencia_de_anios():
    df = pd.DataFrame({'Country Name': ['Wonderland'], 'Country Code': ['WON']})

    warnings = check_expected_columns(df)

    assert any('año' in w for w in warnings)


def test_check_value_range_sin_valores_atipicos():
    df_long = pd.DataFrame({'Country Code': ['WON'], 'Change Rate GDP': [2.5]})

    assert check_value_range(df_long) == []


def test_check_value_range_detecta_valores_fuera_de_rango():
    df_long = pd.DataFrame({'Country Code': ['WON', 'FAI'], 'Change Rate GDP': [2.5, 999.0]})

    warnings = check_value_range(df_long)

    assert len(warnings) == 1
    assert 'FAI' in warnings[0]


def test_check_country_count_sin_ingesta_previa():
    assert check_country_count(new_count=100, previous_count=None) is None


def test_check_country_count_sin_caida_significativa():
    assert check_country_count(new_count=217, previous_count=220) is None


def test_check_country_count_detecta_caida_significativa():
    warning = check_country_count(new_count=150, previous_count=217)

    assert warning is not None
    assert '150' in warning and '217' in warning

"""Tests de src.gdp_pipeline.data_loading."""

import pandas as pd
import pytest

from src.gdp_pipeline.data_loading import load_data


def test_load_data_selecciona_columnas_de_anio_dinamicamente(historic_csv_glob):
    df = load_data(historic_csv_glob)

    assert list(df.columns) == ['Country Name', 'Country Code', '2020', '2021', '2022']
    assert len(df) == 3


def test_load_data_archivo_no_encontrado(missing_csv_glob):
    with pytest.raises(FileNotFoundError):
        load_data(missing_csv_glob)


def test_load_data_csv_vacio(empty_csv_glob):
    with pytest.raises(pd.errors.EmptyDataError, match='vacío'):
        load_data(empty_csv_glob)

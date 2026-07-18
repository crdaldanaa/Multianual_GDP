"""Tests de src.gdp_pipeline.models (contrato de datos GDPRecord)."""

import pandas as pd
import pytest
from pydantic import ValidationError

from src.gdp_pipeline.models import GDPRecord, to_gdp_records


def test_gdp_record_valido():
    record = GDPRecord(country_name='Wonderland', country_code='WON', year=2020, growth_rate=1.5)

    assert record.year == 2020


def test_gdp_record_pais_vacio_falla():
    with pytest.raises(ValidationError):
        GDPRecord(country_name='', country_code='WON', year=2020, growth_rate=1.5)


@pytest.mark.parametrize('year', [1800, 3000])
def test_gdp_record_anio_fuera_de_rango_falla(year):
    with pytest.raises(ValidationError):
        GDPRecord(country_name='Wonderland', country_code='WON', year=year, growth_rate=1.5)


def test_to_gdp_records_valida_dataframe_completo():
    df_long = pd.DataFrame({
        'Country Name': ['Wonderland', 'Fairyland'],
        'Country Code': ['WON', 'FAI'],
        'Year': ['2020', '2021'],
        'Change Rate GDP': [1.5, None],
    })

    records = to_gdp_records(df_long)

    assert len(records) == 2
    assert records[0].country_code == 'WON'

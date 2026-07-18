"""Fixtures compartidas: CSV de ejemplo con el formato de export del Banco Mundial."""

import pytest

HISTORIC_CSV_CONTENT = (
    'Data Source,World Bank\n'
    'Last Updated Date,2026-01-01\n'
    'Country Name,Country Code,Indicator Name,Indicator Code,2020,2021,2022\n'
    'Wonderland,WON,GDP growth,NY.GDP.MKTP.KD.ZG,1.0,2.0,3.0\n'
    ',,GDP growth,NY.GDP.MKTP.KD.ZG,4.0,5.0,6.0\n'
    'Euro area,EMU,GDP growth,NY.GDP.MKTP.KD.ZG,7.0,8.0,9.0\n'
)


@pytest.fixture
def historic_csv_glob(tmp_path) -> str:
    """Escribe un CSV de histórico de PIB válido y devuelve el patrón glob."""
    (tmp_path / 'Historic_PIB_20260101.csv').write_text(HISTORIC_CSV_CONTENT)
    return str(tmp_path / 'Historic_PIB_*.csv')


@pytest.fixture
def empty_csv_glob(tmp_path) -> str:
    """Escribe un CSV vacío y devuelve el patrón glob."""
    (tmp_path / 'Historic_PIB_20260101.csv').write_text('')
    return str(tmp_path / 'Historic_PIB_*.csv')


@pytest.fixture
def missing_csv_glob(tmp_path) -> str:
    """Patrón glob que no matchea ningún archivo."""
    return str(tmp_path / 'NoExiste_*.csv')


METADATA_CSV_CONTENT = (
    'Country Code,Income_Group\n'
    'WON,High income\n'
    'EMU,Agregados\n'
)


@pytest.fixture
def metadata_csv_glob(tmp_path) -> str:
    """Escribe metadata de países (WON real, EMU agregado) y devuelve el patrón glob."""
    (tmp_path / 'Metadata_Country_20260101.csv').write_text(METADATA_CSV_CONTENT)
    return str(tmp_path / 'Metadata_Country_*.csv')

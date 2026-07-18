"""Constantes de configuración del pipeline de PIB multianual."""

HISTORIC_PIB_GLOB = './Data/Historic_PIB_*.csv'
METADATA_GLOB = './Data/Metadata_Country_*.csv'

YEARS_TO_KEEP = 11

AGGREGATE_INCOME_GROUP = 'Agregados'

OUTPUT_HTML_PATH = 'GDP_temporalmap.html'

# Mismo indicador que consume worldwide_PIB.sh; se documenta acá como
# referencia del contrato de datos (la URL de descarga sigue viviendo,
# literal, en el propio script).
WORLD_BANK_INDICATOR_URL = (
    'https://api.worldbank.org/v2/es/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv'
)

MIN_VALID_YEAR = 1960

DUCKDB_PATH = './Data/gdp.duckdb'
DATA_SOURCE_LABEL = 'World Bank NY.GDP.MKTP.KD.ZG'

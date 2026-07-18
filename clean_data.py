from load_data import *

AGGREGATE_INCOME_GROUP = 'Agregados'


def clean_nan_countries(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(subset=['Country Name'])
    return df


def filter_aggregates(df: pd.DataFrame, metadata: pd.DataFrame) -> pd.DataFrame:
    merged = df.merge(metadata, on='Country Code', how='left')
    real_countries = merged[merged['Income_Group'] != AGGREGATE_INCOME_GROUP]
    return real_countries.drop(columns=['Income_Group'])


if __name__=='__main__':
    data = clean_nan_countries(load_data('./Data/Historic_PIB_*.csv'))
    metadata = load_country_metadata('./Data/Metadata_Country_*.csv')
    print(filter_aggregates(data, metadata))
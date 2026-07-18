import pandas as pd
import glob

YEARS_TO_KEEP = 11


def _latest_file(path: str) -> str:
    files = glob.glob(path)
    if not files:
        raise FileNotFoundError(f'No se encontraron archivos en: {path}')
    return sorted(files, reverse=True)[0]


def _year_columns(columns) -> list[str]:
    return [c for c in columns if c.strip().isdigit() and len(c.strip()) == 4]


def _read_csv(file_path: str, **kwargs) -> pd.DataFrame:
    try:
        return pd.read_csv(file_path, **kwargs)
    except pd.errors.EmptyDataError as exc:
        raise pd.errors.EmptyDataError(f'El archivo está vacío: {file_path}') from exc


def load_data(path: str) -> pd.DataFrame:
    raw_data = _read_csv(_latest_file(path), header=2)
    recent_years = _year_columns(raw_data.columns)[-YEARS_TO_KEEP:]
    return raw_data[['Country Name', 'Country Code'] + recent_years]


def load_country_metadata(path: str) -> pd.DataFrame:
    return _read_csv(_latest_file(path))[['Country Code', 'Income_Group']]


if __name__ == '__main__':
    print(type(load_data('./Data/Historic_PIB_*.csv')))

"""Contrato de datos: fila normalizada de tasa de crecimiento del PIB."""

from datetime import date, datetime

import pandas as pd
from pydantic import BaseModel, Field, field_validator

from src.gdp_pipeline.config import MIN_VALID_YEAR


class GDPRecord(BaseModel):
    """Una fila del formato largo: un país, un año, una tasa de crecimiento."""

    country_name: str = Field(min_length=1)
    country_code: str = Field(min_length=3, max_length=3)
    year: int
    growth_rate: float | None

    @field_validator('year')
    @classmethod
    def year_in_range(cls, value: int) -> int:
        max_year = date.today().year + 1
        if not (MIN_VALID_YEAR <= value <= max_year):
            raise ValueError(
                f'year {value} fuera de rango válido [{MIN_VALID_YEAR}, {max_year}]'
            )
        return value


class IngestionRun(BaseModel):
    """Una corrida de ingesta (exitosa o fallida), para observabilidad."""

    started_at: datetime
    finished_at: datetime | None = None
    duration_seconds: float | None = None
    rows_inserted: int | None = None
    country_count: int | None = None
    year_count: int | None = None
    success: bool
    error_message: str | None = None


def to_gdp_records(df_long: pd.DataFrame) -> list[GDPRecord]:
    """Valida cada fila de un DataFrame en formato largo contra `GDPRecord`."""
    return [
        GDPRecord(
            country_name=row['Country Name'],
            country_code=row['Country Code'],
            year=int(row['Year']),
            growth_rate=row['Change Rate GDP'],
        )
        for row in df_long.to_dict(orient='records')
    ]

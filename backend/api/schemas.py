"""Modelos de respuesta HTTP de la API de PIB multianual."""

from datetime import datetime

from pydantic import BaseModel

from backend.domain.entities import GDPRecord


class YearGrowth(BaseModel):
    year: int
    growth_rate: float | None


class CountryHistoryResponse(BaseModel):
    country_code: str
    country_name: str
    history: list[YearGrowth]

    @classmethod
    def from_records(cls, records: list[GDPRecord]) -> 'CountryHistoryResponse':
        return cls(
            country_code=records[0].country_code,
            country_name=records[0].country_name,
            history=[YearGrowth(year=r.year, growth_rate=r.growth_rate) for r in records],
        )


class ComparisonResponse(BaseModel):
    countries: list[CountryHistoryResponse]

    @classmethod
    def from_records(cls, records: list[GDPRecord]) -> 'ComparisonResponse':
        by_country: dict[str, list[GDPRecord]] = {}
        for record in records:
            by_country.setdefault(record.country_code, []).append(record)
        return cls(countries=[CountryHistoryResponse.from_records(rs) for rs in by_country.values()])


class CountryYearGrowth(BaseModel):
    country_code: str
    country_name: str
    growth_rate: float | None


class YearSeriesResponse(BaseModel):
    year: int
    countries: list[CountryYearGrowth]

    @classmethod
    def from_records(cls, year: int, records: list[GDPRecord]) -> 'YearSeriesResponse':
        return cls(
            year=year,
            countries=[
                CountryYearGrowth(
                    country_code=r.country_code,
                    country_name=r.country_name,
                    growth_rate=r.growth_rate,
                )
                for r in records
            ],
        )


class LastUpdateResponse(BaseModel):
    source: str
    loaded_at: datetime
    country_count: int
    row_count: int

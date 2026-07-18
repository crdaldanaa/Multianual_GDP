"""Endpoints REST del histórico de PIB multianual."""

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from backend.api.dependencies import get_repository
from backend.api.schemas import (
    ComparisonResponse,
    CountryHistoryResponse,
    LastUpdateResponse,
    YearSeriesResponse,
)
from backend.domain.repositories import GDPRepository
from backend.use_cases import gdp_use_cases

router = APIRouter()


@router.get('/countries/compare', response_model=ComparisonResponse)
def compare_countries(
    codes: list[str] = Query(..., min_length=1),
    repository: GDPRepository = Depends(get_repository),
) -> ComparisonResponse:
    try:
        records = gdp_use_cases.compare_countries(repository, codes)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not records:
        raise HTTPException(status_code=404, detail='No hay datos para los países pedidos')
    return ComparisonResponse.from_records(records)


@router.get('/countries/{country_code}', response_model=CountryHistoryResponse)
def get_country_history(
    country_code: str = Path(..., pattern=r'^[A-Za-z]{3}$', description='Código ISO-3 del país'),
    repository: GDPRepository = Depends(get_repository),
) -> CountryHistoryResponse:
    records = gdp_use_cases.get_country_history(repository, country_code)
    if not records:
        raise HTTPException(status_code=404, detail=f'No hay datos para el país {country_code!r}')
    return CountryHistoryResponse.from_records(records)


@router.get('/years/{year}', response_model=YearSeriesResponse)
def get_year_series(
    year: int,
    repository: GDPRepository = Depends(get_repository),
) -> YearSeriesResponse:
    records = gdp_use_cases.get_year_series(repository, year)
    if not records:
        raise HTTPException(status_code=404, detail=f'No hay datos para el año {year}')
    return YearSeriesResponse.from_records(year, records)


@router.get('/metadata', response_model=LastUpdateResponse)
def get_last_update(repository: GDPRepository = Depends(get_repository)) -> LastUpdateResponse:
    metadata = gdp_use_cases.get_last_update(repository)
    if metadata is None:
        raise HTTPException(status_code=404, detail='Todavía no hay ninguna ingesta cargada')
    return LastUpdateResponse(**metadata.model_dump())

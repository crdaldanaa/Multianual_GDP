"""Entidades de dominio del backend de PIB multianual."""

from datetime import datetime

from pydantic import BaseModel

from src.gdp_pipeline.models import GDPRecord, IngestionRun

__all__ = ['GDPRecord', 'IngestionMetadata', 'IngestionRun']


class IngestionMetadata(BaseModel):
    """Metadata de la ingesta más reciente disponible en la base."""

    source: str
    loaded_at: datetime
    country_count: int
    row_count: int

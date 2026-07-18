"""Tests de src.gdp_pipeline.ingestion (pipeline completo -> DuckDB)."""

import duckdb

from src.gdp_pipeline.config import HISTORIC_PIB_GLOB, METADATA_GLOB
from src.gdp_pipeline.ingestion import run_ingestion


def test_run_ingestion_inserta_solo_paises_reales(monkeypatch, tmp_path, historic_csv_glob, metadata_csv_glob):
    monkeypatch.setattr('src.gdp_pipeline.ingestion.HISTORIC_PIB_GLOB', historic_csv_glob)
    monkeypatch.setattr('src.gdp_pipeline.ingestion.METADATA_GLOB', metadata_csv_glob)
    db_path = str(tmp_path / 'gdp.duckdb')

    inserted = run_ingestion(db_path)

    assert inserted == 3  # WON x (2020, 2021, 2022); fila sin país y EMU (agregado) quedan afuera
    conn = duckdb.connect(db_path)
    codes = conn.execute('SELECT DISTINCT country_code FROM gdp_growth').fetchall()
    assert codes == [('WON',)]


def test_run_ingestion_dos_veces_versiona_sin_sobrescribir(monkeypatch, tmp_path, historic_csv_glob, metadata_csv_glob):
    monkeypatch.setattr('src.gdp_pipeline.ingestion.HISTORIC_PIB_GLOB', historic_csv_glob)
    monkeypatch.setattr('src.gdp_pipeline.ingestion.METADATA_GLOB', metadata_csv_glob)
    db_path = str(tmp_path / 'gdp.duckdb')

    run_ingestion(db_path)
    run_ingestion(db_path)

    conn = duckdb.connect(db_path)
    count = conn.execute('SELECT COUNT(*) FROM gdp_growth').fetchone()[0]
    loaded_ats = conn.execute('SELECT DISTINCT loaded_at FROM gdp_growth').fetchall()
    assert count == 6
    assert len(loaded_ats) == 2

# PIB Multianual

Plataforma interactiva para la revisión multianual de la tasa de cambio del
PIB por país (datos del Banco Mundial). Ver `roadmap.md` para el historial
de fases y `CLAUDE.md` para la arquitectura y reglas del proyecto.

## Requisitos

- Python 3.10+
- Node 20+ (para `frontend/`)
- Docker + Docker Compose (opcional, para levantar todo con un comando)

## Levantar todo con Docker

```bash
docker compose up --build
```

- Frontend: http://localhost:3000
- API: http://localhost:8000 (docs interactivas en `/docs`)
- El servicio `ingestion` descarga y carga datos nuevos cada 24hs
  (llama a `worldwide_PIB.sh`, que a su vez corre `ingest.py`).

## Desarrollo local (sin Docker)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cd frontend
npm install
```

Correr los tests:

```bash
pytest -q
cd frontend && npm run test
```

Lint y type-check (los mismos que corren en CI, `.github/workflows/ci.yml`):

```bash
ruff check .
mypy src backend
pip-audit -r requirements.txt
cd frontend && npm run lint && npm run build
```

Levantar cada pieza a mano:

```bash
python ingest.py                          # carga la descarga más reciente en DuckDB
uvicorn backend.api.app:app --reload       # API en http://localhost:8000
cd frontend && npm run dev                  # UI en http://localhost:5173
python main.py                                # genera GDP_temporalmap.html (mapa estático)
```

Actualizar los datos manualmente (descarga + ingesta):

```bash
bash worldwide_PIB.sh
```

## Observabilidad

- Métricas Prometheus de la API: `GET /metrics` (requests HTTP) y
  `GET /metrics/ingestion` (duración, cobertura y éxito de la última
  ingesta).
- Logs en formato JSON estructurado (`src/gdp_pipeline/logging_config.py`).
- La actualización automática de datos también corre por GitHub Actions
  (`.github/workflows/ingest.yml`, cron mensual).

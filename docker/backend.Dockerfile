# Imagen compartida por los servicios `backend` e `ingestion` de docker-compose.yml.
FROM python:3.10-slim

WORKDIR /app

# curl/unzip los usa worldwide_PIB.sh (servicio `ingestion`).
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl unzip \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY backend/ backend/
COPY main.py ingest.py worldwide_PIB.sh ./

EXPOSE 8000

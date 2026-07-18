#!/bin/bash
set -e

ARCHIVO_ZIP="./Data/Historic_PIB_$(date +%Y%m%d).zip"
FECHA="$(date +%Y%m%d)"

curl -f -o "$ARCHIVO_ZIP" "https://api.worldbank.org/v2/es/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv"
echo "${ARCHIVO_ZIP##*/} downloaded successfully"

echo "Unzipping ${ARCHIVO_ZIP}..."
unzip -oqq "$ARCHIVO_ZIP" -d ./Data
echo "✔ Unzipping done"

cd ./Data

echo "Renaming country metadata file.."
mv Metadata_Country_API*.csv "./Metadata_Country_${FECHA}.csv"

echo "Deleting unneccesary files.."
find . -maxdepth 1 -type f ! -name "API*.csv" ! -name "Metadata_Country_${FECHA}.csv" -exec rm -f {} +
mv API*.csv "./Historic_PIB_${FECHA}.csv"
echo "✔ Deleting done"

cd ..

echo "Cargando datos en DuckDB..."
python3 ingest.py
echo "✔ Carga en DuckDB completada"

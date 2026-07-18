#!/bin/bash
ARCHIVO_ZIP="./Data/Historic_PIB_$(date +%Y%m%d).zip"

curl -o $ARCHIVO_ZIP "https://api.worldbank.org/v2/es/indicator/NY.GDP.MKTP.KD.ZG?downloadformat=csv"
echo "${ARCHIVO_ZIP##*/} downloaded succesfully"

echo "Unzipping ${ARCHIVO_ZIP}..."
unzip -oqq $ARCHIVO_ZIP -d ./Data
echo "✔ Unzipping done"

cd ./Data

echo "Deleting unneccesary files.."
find . -maxdepth 1 -type f ! -name "API*.csv" -exec rm -f {} +
mv *.csv ./Historic_PIB_$(date +%Y%m%d).csv
echo "✔ Deleting done"

cd ..

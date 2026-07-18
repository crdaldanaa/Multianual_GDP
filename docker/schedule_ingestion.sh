#!/bin/sh
# Loop de actualización automática: reemplaza la ejecución manual de
# worldwide_PIB.sh (que ya termina llamando a ingest.py, ver Fase 2).
# Un fallo de un ciclo (ej. corte de red) no mata el contenedor, se
# reintenta en el próximo ciclo de 24hs.

while true; do
    echo "[$(date -Iseconds)] Ejecutando worldwide_PIB.sh..."
    bash worldwide_PIB.sh || echo "[$(date -Iseconds)] worldwide_PIB.sh falló, se reintenta en el próximo ciclo"
    sleep 86400
done

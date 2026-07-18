# Roadmap Técnico — Plataforma Multianual de Tasa de Cambio del PIB

Estado actual: prototipo de scripts planos (`load_data.py` → `clean_data.py` → `visualization.py` → `main.py`) que genera un mapa choropleth estático en `GDP_temporalmap.html`. No existe todavía backend, frontend, base de datos, tipado, tests ni Docker, pese a que `CLAUDE.md` define ese como el stack objetivo.

Este roadmap parte del estado real (no del ideal) y avanza en fases incrementales hacia la arquitectura descrita en `CLAUDE.md`. Cada fase deja el proyecto en un estado funcional y desplegable — no son etapas "todo o nada".

---

## Fase 0 — Estabilización (bugs y riesgos inmediatos)

**Objetivo:** que el resultado actual (el mapa) sea correcto y que el repositorio esté sano, antes de construir nada nuevo encima.

- [ ] Corregir el bug de idioma en el choropleth: usar `Country Code` (ISO-3) con `locationmode='ISO-3'` en vez de nombres en español con `locationmode='country names'`.
- [ ] Filtrar agregados regionales (`Zona del Euro`, `Asia oriental y el Pacífico`, etc.) antes de graficar, usando el metadata de país del Banco Mundial (columna región vacía = agregado).
- [ ] Reemplazar el slice hardcodeado `np.r_[0, 59:70]` en `load_data.py` por selección dinámica de columnas de año (evita que se rompa cuando el Banco Mundial agregue un nuevo año).
- [ ] Sacar `GDP_temporalmap.html` de git (`git rm --cached`) y agregarlo a `.gitignore` — es un artefacto generado de ~5 MB que no debe versionarse.
- [ ] Resolver el gitlink huérfano `Multianual_GDP` (modo `160000` sin `.gitmodules`): registrarlo como submódulo real o eliminar la referencia.
- [ ] Endurecer `worldwide_PIB.sh`: `set -e`, verificar código de salida de `curl` (`-f`), comillas en `$ARCHIVO_ZIP`, corregir typo "succesfully".
- [ ] Manejo de errores mínimo en `load_data.py` (archivo no encontrado, CSV vacío).

**Entregable:** el mapa actual muestra datos correctos para todos los países y el repo no arrastra basura ni configuración rota.

---

## Fase 1 — Calidad de código y base para Clean Architecture

**Objetivo:** cumplir las reglas ya declaradas en `CLAUDE.md` (tipado, Pydantic, tests, documentación) antes de escalar en funcionalidad.

- [ ] Reestructurar en paquete Python real (`src/` o `app/core/`), eliminar imports con wildcard (`from x import *`).
- [ ] Tipar el 100% de las funciones (`-> pd.DataFrame`, parámetros, etc.).
- [ ] Definir modelos Pydantic para las filas normalizadas (país, año, tasa de crecimiento) — es el contrato de datos que luego usará el backend.
- [ ] Extraer constantes (paths, patrones de columnas, URL del Banco Mundial) a un módulo de configuración.
- [ ] Reemplazar `print`/side effects sueltos por logging.
- [ ] Escribir tests con `pytest` para `load_data`, `clean_nan_countries` y la transformación a formato largo (`pd.melt`), incluyendo casos borde (CSV vacío, país faltante, año fuera de rango).
- [ ] Docstrings en todas las funciones públicas (regla de estilo del proyecto).

**Entregable:** el mismo pipeline de hoy, pero tipado, testeado y documentado — base estable para construir el backend encima.

---

## Fase 2 — Capa de persistencia (DuckDB / PostgreSQL)

**Objetivo:** dejar de re-parsear el CSV en cada ejecución y tener un histórico consultable multianual real.

- [ ] Diseñar esquema (país, código ISO, año, tasa de crecimiento, fuente, fecha de carga).
- [ ] Pipeline de ingesta: CSV del Banco Mundial → validación con Pydantic → carga incremental en **DuckDB** (analítica local, versiones históricas de cada descarga).
- [ ] Evaluar qué vive en **PostgreSQL** vs. DuckDB según el stack declarado: Postgres para estado transaccional de la app (usuarios, configuración, metadata de cargas), DuckDB para el análisis multianual pesado.
- [ ] Versionar cada descarga (no sobrescribir el histórico; permitir comparar revisiones del mismo indicador entre fechas de publicación del Banco Mundial).
- [ ] Automatizar `worldwide_PIB.sh` como job programado (cron / GitHub Actions) que alimenta la base de datos en vez de solo dejar un CSV en disco.

**Entregable:** los datos multianuales quedan en una base consultable, no en archivos sueltos regenerados a mano.

---

## Fase 3 — Backend (FastAPI)

**Objetivo:** exponer los datos vía API, siguiendo la estructura `backend/` / `shared/` de `CLAUDE.md`.

- [ ] Crear `backend/` con Clean Architecture (capas: dominio, casos de uso, infraestructura/adaptadores de datos, API).
- [ ] Endpoints REST: histórico por país, comparación entre países, serie temporal por año, metadata de última actualización.
- [ ] Esquemas Pydantic compartidos entre capa de dominio y capa API (y potencialmente con `shared/` para el frontend vía OpenAPI/TS codegen).
- [ ] Documentación automática (OpenAPI/Swagger de FastAPI).
- [ ] Tests de integración de la API (contra DuckDB/Postgres de prueba).

**Entregable:** API funcional que reemplaza la generación manual del HTML como única forma de consumir los datos.

---

## Fase 4 — Frontend (React)

**Objetivo:** interfaz interactiva real para la revisión multianual, en vez del HTML estático de Plotly.

- [ ] Scaffold de `frontend/` (React + cliente tipado generado desde el OpenAPI del backend).
- [ ] Vista de mapa interactivo (puede seguir usando Plotly.js o D3 en el cliente) consumiendo la API en vez de un archivo pre-renderizado.
- [ ] Controles de navegación multianual (slider de años, selección de país/región, comparación lado a lado).
- [ ] Manejo de estados de carga/error consistente con los datos reales del backend (incluye países sin datos para cierto año, ya no silenciosamente ignorados como hoy).

**Entregable:** experiencia interactiva en el navegador, consumiendo datos vivos del backend.

---

## Fase 5 — Infraestructura y automatización

**Objetivo:** hacer todo lo anterior reproducible y desplegable.

- [ ] `docker-compose` con backend, frontend, PostgreSQL/DuckDB y el job de ingesta.
- [ ] CI (lint + tests + type-check) en cada PR.
- [ ] Programar la actualización automática de datos (reemplaza la ejecución manual de `worldwide_PIB.sh`).
- [ ] Checks de calidad de datos post-ingesta (rango de valores esperado, países faltantes, alertas si el Banco Mundial cambia el formato del CSV).

**Entregable:** el proyecto se levanta con un solo comando y se mantiene actualizado solo.

---

## Fase 6 — Observabilidad y hardening

**Objetivo:** robustez de largo plazo.

- [ ] Logging estructurado y métricas básicas (tiempos de ingesta, errores de parseo, cobertura de países por año).
- [ ] Manejo de errores consistente en toda la cadena (hoy no hay ninguno).
- [ ] Documentación de arquitectura actualizada (`CLAUDE.md` y README reflejando el estado real, no solo el aspiracional).
- [ ] Revisión de seguridad básica (CORS del backend, validación de inputs en la API, dependencias sin vulnerabilidades conocidas).

---

## Notas de priorización

- **Fase 0 es la única bloqueante real hoy**: hay un bug funcional visible (idioma) que invalida el resultado actual del mapa.
- Fases 1–2 se pueden hacer sin comprometerse aún a FastAPI/React — son valor incremental sobre el código existente.
- Fases 3–6 son la construcción de la plataforma descrita en `CLAUDE.md` y solo tienen sentido una vez que el pipeline de datos (Fases 0–2) es confiable.

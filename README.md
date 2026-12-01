# ontology-databricks

Laboratorio para probar cómo una **ontología completa** mejora las respuestas de **Databricks Genie** sobre
Unity Catalog: dominios y subdominios, glosario de negocio (Pages), metric views, wikis y certificación.

> Todos los datos son **sintéticos** (se generan con el notebook 01). No contiene información de ninguna empresa real.

## Requisitos

- Un workspace de Databricks con Unity Catalog, Genie y Discover habilitados
- Permiso para crear esquemas y tablas en un catálogo (por defecto `workspace`; cámbialo en `CAT` en los notebooks y en `sql/`)
- Python 3.9+ con `pyyaml` solo si quieres regenerar las Pages y wikis (`pip install -r requirements.txt`)

## Qué hay en el repo

| Carpeta | Contenido |
|---|---|
| `ontology/` | `ontologia.yml` (dominios, entidades, relaciones, métricas) y `glosario.yml` (14 términos de negocio) |
| `sql/` | Esquemas (00), tres metric views (01 a 03) y certificación (04) |
| `notebooks/` | `01_generar_datos.py` (datos sintéticos) y `02_aplicar_ontologia.py` (aplica la ontología a Unity Catalog) |
| `genie/` | Instrucciones del agente, preguntas de prueba y consultas de referencia con la respuesta correcta |
| `docs/` | Guía paso a paso, y Pages y wikis listas para pegar en Discover y Catalog Explorer |
| `herramientas/` | `generar_paginas.py`: genera y valida Pages y wikis a partir de los YAML |

## Inicio rápido

1. Importa `notebooks/` a tu workspace (Repos / Git folder apuntando a este repo).
2. Ejecuta `sql/00_catalogo_y_esquemas.sql`.
3. Ejecuta `notebooks/01_generar_datos.py` y luego `notebooks/02_aplicar_ontologia.py`.
4. Crea las metric views con `sql/01` a `sql/03` y certifícalas con `sql/04`.
5. Configura el agente Genie con `genie/instrucciones_genie.md` y prueba con `genie/preguntas_prueba.md`.

El detalle, con comprobaciones y los pasos en Discover, está en [docs/guia_laboratorio.md](docs/guia_laboratorio.md).

## Adaptarlo a tu caso

Edita `ontology/ontologia.yml` y `ontology/glosario.yml` con tus dominios y términos, y ejecuta
`python herramientas/generar_paginas.py` para regenerar `docs/paginas/` y `docs/wikis/`.

## Licencia

MIT. Ver [LICENSE](LICENSE).

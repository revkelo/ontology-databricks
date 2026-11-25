# Laboratorio: Genie + ontología (dominios y subdominios)

**Objetivo:** ver cómo una ontología bien documentada (dominios, subdominios, entidades, relaciones,
métricas y sinónimos) mejora las respuestas de Genie.

## Requisitos
- Workspace de Databricks con Unity Catalog y permiso `CREATE CATALOG` (o un catálogo existente).
- SQL Warehouse (serverless recomendado) y un clúster o serverless para los notebooks.

## Pasos
1. **Importa el repo** en Databricks (Repos) o sube las carpetas.
2. Ejecuta `sql/00_catalogo_y_esquemas.sql` en el SQL editor. Crea un esquema por dominio.
3. Ejecuta `notebooks/01_generar_datos.py`. Crea 7 tablas con datos sintéticos.
4. **Primera ronda (sin ontología):** crea un espacio Genie con las 7 tablas, sin instrucciones.
   Haz las preguntas de `genie/preguntas_prueba.md` y anota los resultados en la columna OK.
5. Ajusta `RUTA_YML` y ejecuta `notebooks/02_aplicar_ontologia.py`. Aplica comentarios, tags y llaves PK/FK.
6. **Segunda ronda:** en el mismo espacio pega las instrucciones de `genie/instrucciones_genie.md`
   y repite las preguntas.
7. Compara: qué preguntas mejoraron y cuáles no. Agrega como *ejemplos SQL* las que sigan fallando.

## Qué aporta cada capa
| Capa | Dónde vive | Efecto en Genie |
|---|---|---|
| Dominios y subdominios | esquemas + tags | Orden y contexto de dónde está cada dato |
| Descripciones | comentarios de tabla y columna | Entiende qué significa cada campo |
| Relaciones | PK/FK | Sabe cómo unir tablas |
| Métricas | instrucciones + SQL de ejemplo | Calcula igual cada vez |
| Sinónimos | instrucciones | Entiende el lenguaje del negocio |

## Para ampliar
Para agregar un dominio nuevo (por ejemplo `compras`): añádelo en `ontologia.yml`, crea su esquema en
`sql/00`, genera sus tablas y vuelve a correr el notebook 02.

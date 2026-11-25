# Laboratorio: Genie + ontología (dominios y subdominios)

**Objetivo:** ver cómo una ontología bien documentada (dominios, subdominios, entidades, relaciones,
métricas y sinónimos) mejora las respuestas de Genie.

## Requisitos
- Workspace de Databricks (sirve Free Edition) con Unity Catalog. Se usa el catálogo `workspace`.
- SQL Warehouse serverless y compute serverless para los notebooks.
- El repo copiado en un **Git folder** (Workspace, Create, Git folder).

## Orden de ejecución
Cada paso usa lo que creó el anterior; no los saltes.

1. **Esquemas.** En el SQL Editor ejecuta `sql/00_catalogo_y_esquemas.sql`. Crea 4 esquemas en `workspace`.
2. **Datos.** Notebook `notebooks/01_generar_datos.py` con Run all (Serverless). Crea 7 tablas.
   Verifica el reparto con la última consulta de `genie/consultas_referencia.sql`: ~80 % Cerrado, ~10 % Abierto, ~10 % Cancelado.
3. **Ontología.** Notebook `notebooks/02_aplicar_ontologia.py` con Run all. Aplica comentarios, tags y llaves PK y FK.
   Detecta solo la ruta del YAML; si falla, haz Pull en el Git folder.
4. **Metric view.** En el SQL Editor ejecuta `sql/01_metric_view_ventas.sql`. Crea `workspace.comercial.mv_ventas`.
5. **Ronda 1.** Crea un Genie Agent (menú lateral, Genie Agents, New, Select tables manually) con las 7 tablas de `workspace`,
   **sin `mv_ventas` y sin instrucciones**. Haz las 10 preguntas de `genie/preguntas_prueba.md`, un chat nuevo por pregunta.
6. **Ronda 2.** Agrega `mv_ventas` (pestaña Metric views del selector), pega `genie/instrucciones_genie.md` en Instructions
   y repite las mismas 10 preguntas en el mismo modo (Agent o Chat).
7. **Compara** cada respuesta con `genie/consultas_referencia.sql`.
8. **Discover.** Crea los dominios y certifica `mv_ventas` (ver abajo).

## Comprobaciones que evitan errores
- **Catálogo correcto:** en Resources del agente, cada tabla debe mostrar `workspace.<esquema>` debajo del nombre.
  Si ves otro catálogo (por ejemplo restos de una versión anterior), quita esa tabla y agrega la de `workspace`.
- **Datos verificados:** si el 99 % de los pedidos sale cerrado, el notebook 01 no está actualizado (haz Pull y vuelve a ejecutarlo).
- **Ronda justa:** mismo modo, un chat nuevo por pregunta y exactamente las mismas preguntas.
- **Línea base:** como el notebook 02 se aplica antes de la ronda 1, esta ya tiene descripciones, tags y llaves.
  Lo que se compara es solo metadatos frente a metadatos más la metric view y las instrucciones.

## Dominios en Discover
Los tags `dominio` y `subdominio` que aplica el notebook 02 son tags normales: **no** crean dominios de Discover.
Los dominios reales se crean a mano, cada uno con una tag nueva.

1. Discover, **Create domain**, origen **New tag**.
2. Crea los 4 dominios:

| Tag | Display name | Subtitle | Description |
|---|---|---|---|
| `comercial` | Comercial | Clientes y ventas | Todo lo relacionado con vender: quién compra y qué pedidos hace. |
| `producto` | Producto | Catálogo | Lo que la compañía vende y cómo se clasifica. |
| `logistica` | Logística | Despachos | Movimiento físico del pedido hasta el cliente. |
| `finanzas` | Finanzas | Facturación | Cobro y facturación de lo vendido. |

3. En cada dominio, **Add to Domain**, pestaña Catalog: agrega el esquema completo (`workspace.comercial`, etc.).
   Los assets del esquema heredan el dominio. Si no deja elegir esquemas, agrega las tablas una por una.
4. Subdominios (opcional): **Create subdomain** con **Create a tag**.

| Dominio | Subdominio | Assets |
|---|---|---|
| comercial | clientes | `clientes` |
| comercial | ventas | `pedidos`, `pedido_detalle`, `mv_ventas` |
| producto | catalogo | `productos`, `categorias` |
| logistica | despachos | `despachos` |
| finanzas | facturacion | `facturas` |

5. **Edit Sections** y **Publish** en cada uno. Hasta publicarlo, solo lo ve su creador.
6. Prueba el filtro **Domain** en Discover. Después certifica `mv_ventas` con **Assign certification**.

## Qué aporta cada capa
| Capa | Dónde vive | Efecto en Genie |
|---|---|---|
| Dominios y subdominios | esquemas, tags y dominios de Discover | Orden y contexto de dónde está cada dato |
| Descripciones | comentarios de tabla y columna | Entiende qué significa cada campo |
| Relaciones | PK/FK | Sabe cómo unir tablas |
| Métricas | metric view, instrucciones y SQL de ejemplo | Calcula igual cada vez |
| Sinónimos | metric view e instrucciones | Entiende el lenguaje del negocio |

## Para ampliar
Para agregar un dominio nuevo (por ejemplo `compras`): añádelo en `ontologia.yml`, crea su esquema en
`sql/00`, genera sus tablas, vuelve a correr el notebook 02 y créalo en Discover.

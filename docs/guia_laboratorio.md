# Laboratorio: Genie + ontología (dominios, Pages, metric views y certificación)

**Objetivo:** ver cómo una ontología completa mejora las respuestas de Genie: dominios y subdominios, entidades,
relaciones, glosario de negocio (Pages), metric views, wikis y certificación.

## Qué contiene la ontología
| Pieza | Cuántas | Dónde está |
|---|---|---|
| Dominios y subdominios | 4 dominios, 5 subdominios | `ontology/ontologia.yml` y Discover |
| Entidades (tablas) | 7, con descripciones y llaves PK/FK | `ontology/ontologia.yml` y notebook 02 |
| Glosario de negocio (Pages) | 14 términos | `ontology/glosario.yml` y `docs/paginas/` |
| Metric views | 3 (ventas, logística y finanzas), 9 medidas | `sql/01`, `sql/02` y `sql/03` |
| Wikis | 7, uno por tabla | `docs/wikis/` |
| Certificación | 7 tablas y 3 metric views | `sql/04_certificar.sql` y la interfaz |

Si cambias algo en `glosario.yml` o en `ontologia.yml`, regenera Pages y wikis con `python herramientas/generar_paginas.py`.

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

> **Volver a cero.** `notebooks/99_reiniciar_taller.py` borra los cuatro esquemas con todo su contenido (escribe `BORRAR` en el widget **confirmar** y Run all). Al final trae la lista de lo que se borra a mano: agente de Genie, Pages, dominios y governed tags.
   Detecta solo la ruta del YAML; si falla, haz Pull en el Git folder.
4. **Ronda 1.** Crea un Genie Agent (menú lateral, Genie Agents, New, Select tables manually) con las 7 tablas de `workspace`,
   **sin metric views y sin instrucciones**. Haz las 10 preguntas de `genie/preguntas_prueba.md`, un chat nuevo por pregunta.
   Compara cada respuesta con `genie/consultas_referencia.sql`.
5. **Metric views.** En el SQL Editor ejecuta `sql/01_metric_view_ventas.sql`, `sql/02_metric_view_logistica.sql` y
   `sql/03_metric_view_finanzas.sql`. Cada uno termina con una consulta de prueba.
6. **Ronda 2.** Agrega al agente las 3 metric views (pestaña Metric views del selector), pega `genie/instrucciones_genie.md`
   en Instructions y repite las mismas 10 preguntas en el mismo modo (Agent o Chat).
7. **Discover.** Crea los dominios, las Pages y los wikis, y certifica los assets (ver abajo).
8. **Prueba final.** Con las Pages publicadas y los assets certificados, repite las preguntas 1, 5 y 9 y observa si Genie cita las Pages.

## Comprobaciones que evitan errores
- **Catálogo correcto:** en Resources del agente, cada tabla debe mostrar `workspace.<esquema>` debajo del nombre.
  Si ves otro catálogo (por ejemplo restos de una versión anterior), quita esa tabla y agrega la de `workspace`.
- **Datos verificados:** si el 99 % de los pedidos sale cerrado, el notebook 01 no está actualizado (haz Pull y vuelve a ejecutarlo).
- **Ronda justa:** mismo modo, un chat nuevo por pregunta y exactamente las mismas preguntas.
- **Línea base:** como el notebook 02 se aplica antes de la ronda 1, esta ya tiene descripciones, tags y llaves.
  Lo que se compara es solo metadatos frente a metadatos más las metric views y las instrucciones.

## Discover paso a paso

### Dominios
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
   Los assets del esquema (tablas y metric views) heredan el dominio. Si no deja elegir esquemas, agrega los assets uno por uno.
4. Subdominios (opcional): **Create subdomain** con **Create a tag**.

| Dominio | Subdominio | Assets |
|---|---|---|
| comercial | clientes | `clientes` |
| comercial | ventas | `pedidos`, `pedido_detalle`, `mv_ventas` |
| producto | catalogo | `productos`, `categorias` |
| logistica | despachos | `despachos`, `mv_logistica` |
| finanzas | facturacion | `facturas`, `mv_finanzas` |

5. **Edit Sections** y **Publish** en cada uno. Hasta publicarlo, solo lo ve su creador.
6. Prueba el filtro **Domain** en Discover.

### Pages (glosario de negocio)
Son 14 Pages, una por término, en `docs/paginas/`. Cada archivo trae los campos de la Page: Domain, Owner, Synonyms, Description,
la definición y los Related assets.

- **Una por una:** Discover, **Pages**, **Create page**. Elige el dominio, pega los campos y el cuerpo, y pulsa **Publish**.
- **Todas de una vez:** abre el panel de Genie Code en el editor de Pages, pulsa **Bulk import pages** y adjunta
  `docs/paginas/_todas_las_paginas.md`. Revisa cada borrador antes de publicar.

### Wikis
Hay un archivo por tabla en `docs/wikis/`. En Catalog Explorer abre la tabla, pestaña **Overview**, **Create wiki**,
pega la Description, el cuerpo y los Sources, y pulsa **Publish**. Los wikis están en Beta: pueden no estar habilitados en Free Edition.

### Certificación
1. Ejecuta `sql/04_certificar.sql` para certificar las 7 tablas (requiere el privilegio ASSIGN sobre la etiqueta).
2. Certifica las 3 metric views desde la interfaz: menú de tres puntos del objeto, **Assign certification**, **Certified**, **Save**.
3. En Discover, el filtro **Certified** debe mostrarlos.

## Qué aporta cada capa
| Capa | Dónde vive | Efecto en Genie |
|---|---|---|
| Dominios y subdominios | esquemas, tags y dominios de Discover | Orden y contexto de dónde está cada dato |
| Descripciones y wikis | comentarios de tabla y columna, wikis | Entiende qué significa cada campo |
| Relaciones | PK/FK | Sabe cómo unir tablas |
| Métricas | 3 metric views, instrucciones y SQL de ejemplo | Calcula igual cada vez |
| Glosario (Pages) | Discover | Lo prefiere sobre lo aprendido y lo cita |
| Sinónimos | metric views, Pages e instrucciones | Entiende el lenguaje del negocio |
| Certificación | etiqueta `system.certification_status` | Prioriza lo confiable |

## Lo que no está probado
Las metric views `sql/02` y `sql/03`, `sql/04_certificar.sql`, las Pages y los wikis se escribieron con la documentación oficial,
pero no se han ejecutado en un workspace real. Si algo falla, el mensaje de error indica qué ajustar.

## Para ampliar
Para agregar un dominio nuevo (por ejemplo `compras`): añádelo en `ontologia.yml`, crea su esquema en
`sql/00`, genera sus tablas, vuelve a correr el notebook 02, agrega sus términos a `glosario.yml`,
regenera las Pages y créalo en Discover.

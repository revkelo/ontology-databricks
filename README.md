# 🧠 Genie Ontology en Databricks: taller práctico

![Databricks](https://img.shields.io/badge/Databricks-Unity%20Catalog-FF3621?logo=databricks&logoColor=white)
![Genie](https://img.shields.io/badge/Genie-Agents-1B3139)
![Datos](https://img.shields.io/badge/datos-100%25%20sint%C3%A9ticos-2ea44f)
![Licencia](https://img.shields.io/badge/licencia-MIT-blue)

Taller para comprobar **cuánto mejora Databricks Genie cuando le das una ontología completa**: dominios y subdominios,
glosario de negocio (Pages), metric views, wikis y certificación, todo sobre Unity Catalog.
Funciona en **Databricks Free Edition**.

> Todos los datos se generan con un notebook y son **sintéticos**. El repo no contiene información de ninguna empresa real.

![Una respuesta de Genie que cita una Page del glosario](docs/img/genie_respuesta_page.png)
<sub>Genie responde apoyándose en una Page del glosario (dominio, sinónimos y descripción). Captura de la interfaz de Databricks.</sub>

## 📖 El caso

Una compañía ficticia de comercio vende productos a clientes (corporativos, pymes y personas), los despacha y los factura.
Sus datos viven en siete tablas repartidas en **cuatro dominios** que se cruzan a través de `pedidos`.
Cuando un analista le pregunta a Genie *"¿cuánta cartera vencida tiene el segmento Corporativo?"*, Genie tiene que:

- saber que **cartera vencida** es una métrica con una definición única, no un `SUM` que se inventa cada vez;
- saber que *comprador* y *cliente* son lo mismo, y que **ventas** significa *ventas netas* (sin pedidos cancelados);
- cruzar finanzas con comercial pasando por la llave correcta.

Sin ese contexto adivina. El taller mide la diferencia con **dos rondas** de las mismas 10 preguntas:

| | Ronda 1 | Ronda 2 |
|---|---|---|
| Datos | 7 tablas con descripciones, tags y llaves PK/FK | Las mismas |
| Metric views | ❌ | ✅ `mv_ventas`, `mv_logistica`, `mv_finanzas` |
| Instrucciones del agente | ❌ | ✅ |
| Pages, dominios y certificación | ❌ | ✅ (prueba final) |

```mermaid
flowchart LR
    Y[ontologia.yml<br/>glosario.yml] --> N[Notebook 02]
    N --> UC[(Unity Catalog<br/>comentarios · tags · PK/FK)]
    SQL[sql/01 a 03<br/>metric views] --> UC
    Y --> G[generar_paginas.py]
    G --> D[Discover<br/>Pages y wikis]
    UC --> GE{{Genie Agent}}
    D --> GE
    I[instrucciones_genie.md] --> GE
    GE --> R[Respuestas consistentes<br/>y con sinónimos]
```

## 🗂️ Modelo de datos

```mermaid
erDiagram
    CLIENTES ||--o{ PEDIDOS : realiza
    PEDIDOS ||--|{ PEDIDO_DETALLE : contiene
    PRODUCTOS ||--o{ PEDIDO_DETALLE : "se vende en"
    CATEGORIAS ||--o{ PRODUCTOS : clasifica
    PEDIDOS ||--o| DESPACHOS : "se envía en"
    PEDIDOS ||--o| FACTURAS : "se cobra con"
```

| Dominio | Subdominio | Tablas |
|---|---|---|
| comercial | clientes · ventas | `clientes`, `pedidos`, `pedido_detalle` |
| producto | catálogo | `productos`, `categorias` |
| logística | despachos | `despachos` |
| finanzas | facturación | `facturas` |

## ✅ Requisitos

- Workspace de Databricks con **Unity Catalog, Genie y Discover** (sirve Free Edition).
- SQL Warehouse serverless y compute serverless para los notebooks.
- El taller usa el catálogo `workspace`. Si usas otro (en las capturas se ve `ontology_lab`), cámbialo en `sql/`, en `CAT` de los notebooks y en `ontology/ontologia.yml`.
- Python 3.9+ con `pyyaml` solo si quieres regenerar las Pages: `pip install -r requirements.txt`.

## 🚀 Paso a paso

### 1. Traer el repositorio

En el workspace: **Workspace → Create → Git folder** y pega la URL de este repo.

![Git folder con el repositorio](docs/img/01_git_folder.png)

### 2. Crear los esquemas y los datos

1. En el SQL Editor ejecuta [`sql/00_catalogo_y_esquemas.sql`](sql/00_catalogo_y_esquemas.sql): crea un esquema por dominio.
2. Ejecuta [`notebooks/01_generar_datos.py`](notebooks/01_generar_datos.py) con *Run all* (Serverless): crea las 7 tablas con datos aleatorios reproducibles.
   Debe quedar ~80 % de pedidos Cerrados, ~10 % Abiertos y ~10 % Cancelados.

### 3. Aplicar la ontología

Ejecuta [`notebooks/02_aplicar_ontologia.py`](notebooks/02_aplicar_ontologia.py). Lee [`ontology/ontologia.yml`](ontology/ontologia.yml)
y aplica comentarios, tags (`dominio`, `subdominio`) y llaves PK/FK en Unity Catalog.

### 4. Ronda 1: Genie solo con las tablas

Menú lateral → **Genie Agents → New → Select tables manually**.

![Crear el agente](docs/img/04_crear_agente.png)

Elige las 7 tablas, **sin metric views y sin instrucciones**:

![Conectar los datos](docs/img/05_conectar_datos.png)

Revisa en *Resources* que cada tabla muestre el catálogo y esquema correctos:

![Recursos del agente](docs/img/07_agente_recursos.png)

Haz las 10 preguntas de [`genie/preguntas_prueba.md`](genie/preguntas_prueba.md), **un chat nuevo por pregunta**, y compara con
[`genie/consultas_referencia.sql`](genie/consultas_referencia.sql). Anota cuántas salen bien.

### 5. Metric views

Ejecuta en el SQL Editor [`sql/01`](sql/01_metric_view_ventas.sql), [`sql/02`](sql/02_metric_view_logistica.sql) y
[`sql/03`](sql/03_metric_view_finanzas.sql). Cada métrica queda definida una sola vez y se consulta con `MEASURE()`.

### 6. Ronda 2: metric views + instrucciones

Agrega las 3 metric views al agente (pestaña *Metric views* del selector), pega [`genie/instrucciones_genie.md`](genie/instrucciones_genie.md)
en *Instructions* y repite **las mismas 10 preguntas** en el mismo modo (Agent o Chat).

![Configuración del agente](docs/img/06_agente_about.png)

### 7. Discover: dominios, Pages, wikis y certificación

**Dominios.** *Discover → Create → Create domain*, uno por dominio de la ontología.

![Menú Create de Discover](docs/img/02_discover_crear.png)
![Dominios creados](docs/img/03_dominios_creados.png)

**Pages (glosario).** *Create → Create page*. El contenido de cada una está listo en [`docs/paginas/`](docs/paginas)
(o todas juntas en `_todas_las_paginas.md`).

![Ejemplo de una Page](docs/img/08_page_ejemplo.png)

**Wikis.** En cada tabla, pestaña *Overview*, pega el texto de [`docs/wikis/`](docs/wikis).

![Wiki en una tabla](docs/img/wiki_overview.png)

**Certificación.** Con [`sql/04_certificar.sql`](sql/04_certificar.sql) o desde la interfaz:

| Asignar certificación | Buscar lo certificado |
|---|---|
| ![Asignar certificación](docs/img/cert_dialogo.png) | ![Búsqueda de certificadas](docs/img/09_busqueda_certificadas.png) |

### 8. Prueba final

Con las Pages publicadas y los assets certificados, repite las preguntas 1, 5 y 9 y mira si Genie cita las Pages.

## 🧪 Las 10 preguntas

Cubren métricas, joins de varias tablas, sinónimos y una pregunta trampa
(*¿cuál es el salario promedio de los clientes?*) que Genie debe responder diciendo que no hay información.
Detalle en [`genie/preguntas_prueba.md`](genie/preguntas_prueba.md).

## 🛠️ Si algo falla

| Síntoma | Causa y solución |
|---|---|
| Una tabla del agente muestra otro catálogo | Quita esa tabla y agrega la del catálogo del taller |
| El 99 % de los pedidos sale Cerrado | Notebook 01 desactualizado: haz *Pull* en el Git folder y vuelve a ejecutarlo |
| El notebook 02 no encuentra el YAML | Haz *Pull* en el Git folder; la ruta se detecta sola desde la ubicación del notebook |
| Las rondas no son comparables | Usa el mismo modo, un chat nuevo por pregunta y exactamente las mismas preguntas |

La guía completa está en [`docs/guia_laboratorio.md`](docs/guia_laboratorio.md).

## 📦 Estructura del repo

| Carpeta | Contenido |
|---|---|
| [`ontology/`](ontology) | `ontologia.yml` (dominios, entidades, relaciones, métricas) y `glosario.yml` (14 términos) |
| [`sql/`](sql) | Esquemas, tres metric views y certificación |
| [`notebooks/`](notebooks) | Datos sintéticos y aplicación de la ontología |
| [`genie/`](genie) | Instrucciones del agente, preguntas de prueba y consultas de referencia |
| [`docs/`](docs) | Guía, Pages y wikis listas para pegar, e imágenes |
| [`herramientas/`](herramientas) | `generar_paginas.py`: genera y valida Pages y wikis desde los YAML |

## 🔧 Adáptalo a tu caso

1. Edita `ontology/ontologia.yml` y `ontology/glosario.yml` con tus dominios, tablas y términos.
2. Ejecuta `python herramientas/generar_paginas.py` para regenerar `docs/paginas/` y `docs/wikis/`.
3. Vuelve a correr el notebook 02 para propagar comentarios, tags y llaves.

## 🤝 Contribuir y licencia

Issues y PRs son bienvenidos. Licencia [MIT](LICENSE).

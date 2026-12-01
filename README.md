# 🧠 Genie Ontology en Databricks

![Databricks](https://img.shields.io/badge/Databricks-Unity%20Catalog-FF3621?logo=databricks&logoColor=white)
![Genie](https://img.shields.io/badge/Genie-Ontology-1B3139)
![Datos](https://img.shields.io/badge/datos-100%25%20sint%C3%A9ticos-2ea44f)
![Licencia](https://img.shields.io/badge/licencia-MIT-blue)

Laboratorio práctico para comprobar **cuánto mejora Databricks Genie cuando le das una ontología completa**:
dominios y subdominios, glosario de negocio (Pages), metric views, wikis y certificación, todo sobre Unity Catalog.

> Los datos se generan con un notebook y son **sintéticos**. El repo no contiene información de ninguna empresa real.

![Una respuesta de Genie que cita una Page del glosario](docs/img/genie_respuesta_page.png)
<sub>Genie responde apoyándose en una Page del glosario (con dominio, sinónimos y descripción). Captura de la interfaz de Databricks.</sub>

## 🎯 El problema que resuelve

Sin contexto, Genie adivina: no sabe que *comprador* es lo mismo que *cliente*, que las ventas netas excluyen los pedidos
cancelados, ni cómo cruzar logística con finanzas. La ontología le da ese significado y las **metric views** le dan
una sola definición de cada métrica.

```mermaid
flowchart LR
    Y[ontologia.yml<br/>glosario.yml] --> N[Notebook 02]
    N --> UC[(Unity Catalog<br/>comentarios · tags · PK/FK)]
    SQL[sql/01-03<br/>metric views] --> UC
    Y --> G[generar_paginas.py]
    G --> D[Discover<br/>Pages y wikis]
    UC --> GE{{Genie}}
    D --> GE
    I[instrucciones_genie.md] --> GE
    GE --> R[Respuestas consistentes<br/>y con sinónimos]
```

## 🗂️ Modelo del laboratorio

Cuatro dominios de negocio que se cruzan a través de `pedidos`:

```mermaid
erDiagram
    CLIENTES ||--o{ PEDIDOS : realiza
    PEDIDOS ||--|{ PEDIDO_DETALLE : contiene
    PRODUCTOS ||--o{ PEDIDO_DETALLE : "se vende en"
    CATEGORIAS ||--o{ PRODUCTOS : clasifica
    PEDIDOS ||--o| DESPACHOS : "se envía en"
    PEDIDOS ||--o| FACTURAS : "se cobra con"
```

| Dominio | Subdominio | Entidades |
|---|---|---|
| comercial | clientes · ventas | clientes, pedidos, pedido_detalle |
| producto | catálogo | productos, categorías |
| logística | despachos | despachos |
| finanzas | facturación | facturas |

## 📦 Qué hay en el repo

| Carpeta | Contenido |
|---|---|
| [`ontology/`](ontology) | `ontologia.yml` (dominios, entidades, relaciones, métricas) y `glosario.yml` (14 términos) |
| [`sql/`](sql) | Esquemas (00), tres metric views (01 a 03) y certificación (04) |
| [`notebooks/`](notebooks) | `01_generar_datos.py` (datos sintéticos) y `02_aplicar_ontologia.py` (aplica la ontología) |
| [`genie/`](genie) | Instrucciones del agente, 10 preguntas de prueba y consultas SQL de referencia |
| [`docs/`](docs) | Guía paso a paso, y Pages y wikis listas para pegar en Discover |
| [`herramientas/`](herramientas) | `generar_paginas.py`: genera y valida Pages y wikis desde los YAML |

## ✅ Requisitos

- Workspace de Databricks con **Unity Catalog, Genie y Discover** habilitados.
- Permiso para crear esquemas y tablas en un catálogo (por defecto `workspace`; cámbialo en `CAT` y en `sql/`).
- Python 3.9+ con `pyyaml` solo si quieres regenerar las Pages: `pip install -r requirements.txt`.

## 🚀 Inicio rápido

1. Crea una **Git folder** en Databricks apuntando a este repo.
2. Ejecuta `sql/00_catalogo_y_esquemas.sql`.
3. Ejecuta `notebooks/01_generar_datos.py` y luego `notebooks/02_aplicar_ontologia.py`.
4. Crea las metric views (`sql/01` a `sql/03`) y certifícalas con `sql/04`.
5. Crea el espacio Genie con [`genie/instrucciones_genie.md`](genie/instrucciones_genie.md) y pruébalo con
   [`genie/preguntas_prueba.md`](genie/preguntas_prueba.md).

El detalle, con comprobaciones, está en [`docs/guia_laboratorio.md`](docs/guia_laboratorio.md).

## 🖥️ Lo que verás en Discover

| Dominios | Certificación |
|---|---|
| ![Crear un dominio](docs/img/dominio_modal.png) | ![Asignar certificación](docs/img/cert_dialogo.png) |

Y una wiki en cada tabla, con descripción, advertencias por columna y linaje:

![Wiki de una tabla en Catalog Explorer](docs/img/wiki_overview.png)

## 🧪 Cómo medir la mejora

Haz las 10 preguntas de [`genie/preguntas_prueba.md`](genie/preguntas_prueba.md) **antes y después** de aplicar la ontología
y marca cuáles salen bien. Incluyen casos de métricas, joins de varias tablas, sinónimos y una pregunta trampa
(*salario promedio de los clientes*) que Genie debe responder diciendo que no hay información.
La respuesta correcta de cada una está en [`genie/consultas_referencia.sql`](genie/consultas_referencia.sql).

## 🔧 Adáptalo a tu caso

1. Edita `ontology/ontologia.yml` y `ontology/glosario.yml` con tus dominios, tablas y términos.
2. Ejecuta `python herramientas/generar_paginas.py` para regenerar `docs/paginas/` y `docs/wikis/`.
3. Vuelve a correr el notebook 02 para propagar comentarios, tags y llaves a Unity Catalog.

## 🤝 Contribuir

Issues y PRs son bienvenidos: nuevas preguntas de prueba, otros dominios de ejemplo o mejoras a la guía.

## 📄 Licencia

[MIT](LICENSE).

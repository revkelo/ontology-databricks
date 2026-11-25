# ontology-databricks

Laboratorio para probar cómo una **ontología completa** mejora las respuestas de **Databricks Genie** sobre
Unity Catalog: dominios y subdominios, glosario de negocio (Pages), metric views, wikis y certificación.

- `ontology/ontologia.yml`: dominios, subdominios, entidades, relaciones y métricas
- `ontology/glosario.yml`: 14 términos de negocio, cada uno una Page de Discover
- `sql/`: esquemas (00), tres metric views (01 a 03) y certificación (04)
- `notebooks/`: datos sintéticos (01), aplicación de la ontología a Unity Catalog (02) y reinicio del taller (99), que borra todo para volver a cero
- `genie/`: instrucciones del agente, preguntas de prueba y consultas de referencia con la respuesta correcta
- `docs/guia_laboratorio.md`: paso a paso, comprobaciones y Discover (dominios, Pages, wikis y certificación)
- `docs/paginas/` y `docs/wikis/`: contenido listo para pegar en Discover y Catalog Explorer (generado)
- `herramientas/generar_paginas.py`: genera y valida Pages y wikis a partir de los YAML
- `presentacion/`: fuentes de la presentación del taller (JSON, diagramas y scripts)

Empieza por [docs/guia_laboratorio.md](docs/guia_laboratorio.md).

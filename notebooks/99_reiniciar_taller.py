# Databricks notebook source
# MAGIC %md
# MAGIC # 99 · Reiniciar el taller (borrar todo y volver a cero)
# MAGIC Borra lo que el taller crea en Unity Catalog para poder ejecutarlo otra vez desde el paso 2.
# MAGIC
# MAGIC **Qué borra este notebook** (todo dentro del catálogo `workspace`):
# MAGIC - Los esquemas `comercial`, `producto`, `logistica` y `finanzas`, con `CASCADE`.
# MAGIC - Con ellos se van las 7 tablas, las 3 metric views, sus comentarios, tags, llaves PK y FK y la certificación.
# MAGIC
# MAGIC **Qué no borra** (no se puede desde SQL; se hace a mano, ver la última celda):
# MAGIC el agente de Genie, los dominios de Discover, las Pages y las governed tags que crearon los dominios.
# MAGIC
# MAGIC No toca el catálogo `workspace` ni ningún otro esquema.
# MAGIC
# MAGIC **Para ejecutarlo**: escribe `BORRAR` en el widget **confirmar** de arriba y pulsa **Run all**.
# MAGIC No se puede deshacer.

# COMMAND ----------

CAT = "workspace"
ESQUEMAS = ["comercial", "producto", "logistica", "finanzas"]

dbutils.widgets.text("confirmar", "", "Escribe BORRAR para confirmar")

# COMMAND ----------

# 1. Qué hay ahora (solo lectura): esto es lo que se va a borrar
lista = ", ".join(f"'{e}'" for e in ESQUEMAS)
existentes = [r.schema_name for r in spark.sql(
    f"SELECT schema_name FROM {CAT}.information_schema.schemata WHERE schema_name IN ({lista})").collect()]
print("Esquemas del taller que existen:", existentes or "ninguno")

if existentes:
    display(spark.sql(f"""
      SELECT table_schema AS esquema, table_name AS objeto, table_type AS tipo
      FROM {CAT}.information_schema.tables
      WHERE table_schema IN ({lista})
      ORDER BY 1, 2"""))

# COMMAND ----------

# 2. Confirmación: sin BORRAR en el widget, el notebook se detiene aquí
if dbutils.widgets.get("confirmar").strip() != "BORRAR":
    dbutils.notebook.exit("No se borró nada: escribe BORRAR en el widget 'confirmar' y vuelve a ejecutar.")

# COMMAND ----------

# 3. Quitar primero las llaves foráneas: hay FK entre esquemas (por ejemplo, finanzas.facturas -> comercial.pedidos)
#    y no conviene que el orden de borrado de los esquemas dependa de ellas.
if existentes:
    fks = spark.sql(f"""
      SELECT table_schema, table_name, constraint_name
      FROM {CAT}.information_schema.table_constraints
      WHERE constraint_type = 'FOREIGN KEY' AND table_schema IN ({lista})""").collect()
    for r in fks:
        spark.sql(f"ALTER TABLE {CAT}.{r.table_schema}.{r.table_name} DROP CONSTRAINT IF EXISTS {r.constraint_name}")
        print("FK borrada:", f"{r.table_schema}.{r.table_name}", r.constraint_name)
    print(f"{len(fks)} llaves foráneas borradas")

# COMMAND ----------

# 4. Borrar los cuatro esquemas con todo lo que contienen
for e in ESQUEMAS:
    spark.sql(f"DROP SCHEMA IF EXISTS {CAT}.{e} CASCADE")
    print("Esquema borrado:", f"{CAT}.{e}")

# COMMAND ----------

# 5. Verificación: debe salir vacío
quedan = spark.sql(
    f"SELECT schema_name FROM {CAT}.information_schema.schemata WHERE schema_name IN ({lista})").collect()
if quedan:
    raise Exception(f"Quedaron esquemas sin borrar: {[r.schema_name for r in quedan]}")
print("Listo: no queda ningún esquema del taller en", CAT)
dbutils.widgets.remove("confirmar")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Limpieza a mano (fuera de Unity Catalog)
# MAGIC Esto no se borra con SQL. Hazlo antes de repetir el taller para que Genie no use nada viejo:
# MAGIC
# MAGIC 1. **Agente de Genie**: en **Genie**, abre el agente del taller, menú de tres puntos y **Delete**.
# MAGIC 2. **Pages**: en **Discover**, **Pages**, borra las 14 Pages del glosario (o despublícalas).
# MAGIC 3. **Dominios**: en **Discover**, borra los dominios Comercial, Producto, Logística y Finanzas,
# MAGIC    con sus subdominios.
# MAGIC 4. **Governed tags**: los dominios se crearon con tags nuevas (`comercial`, `producto`, `logistica`, `finanzas`).
# MAGIC    Si quieres crearlas otra vez con **New tag**, bórralas en **Catalog**, **Governed tags**.
# MAGIC
# MAGIC Después vuelve al **paso 2** de la guía: ejecutar `sql/00_catalogo_y_esquemas.sql`.

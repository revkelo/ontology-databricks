# Databricks notebook source
# MAGIC %md
# MAGIC # 02 · Aplicar la ontología a Unity Catalog
# MAGIC Lee `ontology/ontologia.yml` y escribe en las tablas: comentarios, tags de dominio/subdominio
# MAGIC y llaves PK/FK informativas. Genie usa todo esto para entender los datos.
# MAGIC
# MAGIC La ruta del archivo YAML se detecta sola a partir de la ubicación de este notebook.

# COMMAND ----------

import os
import yaml

# Este notebook vive en <repo>/notebooks/; el YAML está en <repo>/ontology/. No hace falta escribir ninguna ruta.
ruta_notebook = dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get()
RAIZ_REPO = "/Workspace" + os.path.dirname(os.path.dirname(ruta_notebook))
RUTA_YML = RAIZ_REPO + "/ontology/ontologia.yml"
print("Leyendo:", RUTA_YML)
if not os.path.exists(RUTA_YML):
    raise FileNotFoundError(f"No existe {RUTA_YML}. Haz Pull en el Git folder y revisa que la carpeta ontology/ esté en el repo.")
with open(RUTA_YML, encoding="utf-8") as f:
    onto = yaml.safe_load(f)
CAT = onto["catalogo"]
ents = onto["entidades"]


def q(texto):
    return str(texto).replace("'", "''")


def fqn(nombre):
    return f"{CAT}.{ents[nombre]['dominio']}.{nombre}"

# COMMAND ----------

# Comentarios y tags de dominio / subdominio
for nombre, e in ents.items():
    t = fqn(nombre)
    spark.sql(f"COMMENT ON TABLE {t} IS '{q(e['descripcion'])}'")
    spark.sql(f"ALTER TABLE {t} SET TAGS ('dominio' = '{e['dominio']}', 'subdominio' = '{e['subdominio']}')")
    for col, desc in e["columnas"].items():
        spark.sql(f"ALTER TABLE {t} ALTER COLUMN {col} COMMENT '{q(desc)}'")
    print("ok", t)

# COMMAND ----------

# Llaves primarias (requieren columnas NOT NULL) y luego foráneas
for nombre, e in ents.items():
    t = fqn(nombre)
    for c in e["pk"]:
        spark.sql(f"ALTER TABLE {t} ALTER COLUMN {c} SET NOT NULL")
    spark.sql(f"ALTER TABLE {t} DROP CONSTRAINT IF EXISTS pk_{nombre}")
    spark.sql(f"ALTER TABLE {t} ADD CONSTRAINT pk_{nombre} PRIMARY KEY ({', '.join(e['pk'])})")

for nombre, e in ents.items():
    for fk in e.get("fks", []):
        t, ref = fqn(nombre), fqn(fk["referencia"])
        n = f"fk_{nombre}_{fk['referencia']}"
        spark.sql(f"ALTER TABLE {t} DROP CONSTRAINT IF EXISTS {n}")
        spark.sql(f"ALTER TABLE {t} ADD CONSTRAINT {n} FOREIGN KEY ({', '.join(fk['columnas'])}) "
                  f"REFERENCES {ref} ({', '.join(fk['ref_columnas'])})")
print("Llaves aplicadas")

# COMMAND ----------

# Verificación
display(spark.sql(f"""
  SELECT table_schema AS dominio, table_name, comment
  FROM {CAT}.information_schema.tables
  WHERE table_schema IN ('comercial', 'producto', 'logistica', 'finanzas')
  ORDER BY 1, 2"""))

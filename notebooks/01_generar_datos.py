# Databricks notebook source
# MAGIC %md
# MAGIC # 01 · Datos sintéticos
# MAGIC Crea las tablas de cada dominio con datos aleatorios reproducibles (semilla fija).
# MAGIC Antes ejecuta `sql/00_catalogo_y_esquemas.sql`.

# COMMAND ----------

from pyspark.sql import functions as F

CAT = "workspace"
N_CLIENTES, N_PRODUCTOS, N_PEDIDOS = 500, 80, 5000


def aleatorio(id_col, semilla):
    """Número pseudoaleatorio entre 0 y 1, determinista por fila (hash del id y de la semilla).
    No usa rand(): un rand() repetido dentro de varios when() se evalúa por separado y descuadra los porcentajes."""
    return F.pmod(F.hash(F.col(id_col), F.lit(semilla)), F.lit(1000)) / 1000.0


def pick(col, opciones):
    """Elige un valor de la lista según un número entre 0 y 1 (reparto uniforme entre las opciones)."""
    n = len(opciones)
    expr = F.lit(opciones[-1])
    for i in reversed(range(n - 1)):
        expr = F.when(col < (i + 1) / n, F.lit(opciones[i])).otherwise(expr)
    return expr


def guardar(df, dominio, tabla):
    df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{CAT}.{dominio}.{tabla}")
    print(f"{CAT}.{dominio}.{tabla}: {spark.table(f'{CAT}.{dominio}.{tabla}').count()} filas")


def fecha(desde, dias, semilla):
    return F.date_add(F.lit(desde).cast("date"), (F.rand(semilla) * dias).cast("int"))


def serie(n, nombre_id):
    return spark.range(1, n + 1).select(F.col("id").cast("int").alias(nombre_id))

# COMMAND ----------

# Producto
cats = spark.createDataFrame(
    [(1, "Pinturas"), (2, "Herramientas"), (3, "Acabados"), (4, "Accesorios")],
    "categoria_id INT, nombre STRING")
guardar(cats, "producto", "categorias")

productos = (serie(N_PRODUCTOS, "producto_id")
    .withColumn("nombre", F.concat(F.lit("Producto "), F.col("producto_id")))
    .withColumn("categoria_id", (F.col("producto_id") % 4 + 1).cast("int"))
    .withColumn("costo", F.round(F.rand(1) * 90000 + 10000, 0)))
guardar(productos, "producto", "productos")

# COMMAND ----------

# Comercial
ciudades = ["Medellín", "Bogotá", "Cali", "Barranquilla", "Bucaramanga"]
clientes = (serie(N_CLIENTES, "cliente_id")
    .withColumn("nombre", F.concat(F.lit("Cliente "), F.col("cliente_id")))
    .withColumn("segmento", pick(aleatorio("cliente_id", 2), ["Corporativo", "Pyme", "Personas"]))
    .withColumn("ciudad", pick(aleatorio("cliente_id", 3), ciudades))
    .withColumn("fecha_alta", fecha("2023-01-01", 700, 4)))
guardar(clientes, "comercial", "clientes")

pedidos = (serie(N_PEDIDOS, "pedido_id")
    .withColumn("cliente_id", (F.rand(5) * N_CLIENTES + 1).cast("int"))
    .withColumn("fecha_pedido", fecha("2025-01-01", 330, 6))
    .withColumn("canal", pick(aleatorio("pedido_id", 7), ["Tienda", "Web", "Distribuidor"]))
    .withColumn("estado", pick(aleatorio("pedido_id", 8), ["Cerrado"] * 8 + ["Abierto", "Cancelado"])))
guardar(pedidos, "comercial", "pedidos")

# 1 a 3 líneas por pedido; el producto depende de pedido y línea, así no se repite dentro del pedido
detalle = (pedidos.select("pedido_id")
    .withColumn("linea", F.explode(F.sequence(F.lit(1), (F.rand(9) * 3 + 1).cast("int"))))
    .withColumn("producto_id", ((F.col("pedido_id") * 7 + F.col("linea") * 13) % N_PRODUCTOS + 1).cast("int"))
    .withColumn("cantidad", (F.rand(10) * 20 + 1).cast("int"))
    .withColumn("precio_unitario", F.round(F.rand(11) * 150000 + 20000, 0))
    .drop("linea"))
guardar(detalle, "comercial", "pedido_detalle")

# COMMAND ----------

# Logística: se despachan los pedidos no cancelados
despachos = (spark.table(f"{CAT}.comercial.pedidos").filter("estado <> 'Cancelado'")
    .withColumn("despacho_id", F.col("pedido_id"))
    .withColumn("fecha_despacho", F.date_add("fecha_pedido", (F.rand(12) * 3).cast("int") + 1))
    .withColumn("dias", (F.rand(13) * 8 + 1).cast("int"))
    .withColumn("estado_entrega", pick(aleatorio("pedido_id", 14), ["Entregado"] * 17 + ["En ruta", "En ruta", "Devuelto"]))
    .withColumn("fecha_entrega", F.when(F.col("estado_entrega") == "Entregado",
                                        F.date_add("fecha_despacho", F.col("dias"))))
    .select("despacho_id", "pedido_id", "fecha_despacho", "fecha_entrega", "estado_entrega"))
guardar(despachos, "logistica", "despachos")

# Finanzas: una factura por cada pedido cerrado
valores = (spark.table(f"{CAT}.comercial.pedido_detalle").groupBy("pedido_id")
    .agg(F.sum(F.col("cantidad") * F.col("precio_unitario")).alias("valor_total")))
facturas = (spark.table(f"{CAT}.comercial.pedidos").filter("estado = 'Cerrado'").join(valores, "pedido_id")
    .withColumn("factura_id", F.col("pedido_id"))
    .withColumn("fecha_factura", F.date_add("fecha_pedido", 2))
    .withColumn("estado_pago", pick(aleatorio("pedido_id", 15), ["Pagada"] * 7 + ["Pendiente", "Pendiente", "Vencida"]))
    .select("factura_id", "pedido_id", "fecha_factura", "valor_total", "estado_pago"))
guardar(facturas, "finanzas", "facturas")

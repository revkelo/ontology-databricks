# Instrucciones para el agente Genie

**Ronda 2.** Agrega al agente las 3 metric views (pestaña **Metric views** del selector de datos):
`workspace.comercial.mv_ventas`, `workspace.logistica.mv_logistica` y `workspace.finanzas.mv_finanzas`,
y pega lo siguiente en **Instructions**. En la ronda 1 no se agrega nada de esto.

## Instrucciones generales (texto)

- Responde en español. Los valores monetarios están en pesos colombianos (COP).
- Los datos se organizan por dominio: comercial (clientes, ventas), producto (catálogo),
  logística (despachos) y finanzas (facturación). Cada tabla tiene los tags `dominio` y `subdominio`.
- Para métricas (ventas, margen, días de entrega, devoluciones, facturación, cartera) usa primero las metric views
  con `MEASURE()`: `mv_ventas` para ventas y margen, `mv_logistica` para entregas y devoluciones, `mv_finanzas` para facturación y cartera.
  Usa las tablas solo para listados o cuando ninguna metric view tenga la medida.
- Para unir tablas usa las llaves: pedidos.cliente_id -> clientes; pedido_detalle.pedido_id -> pedidos;
  pedido_detalle.producto_id -> productos; productos.categoria_id -> categorias;
  despachos.pedido_id -> pedidos; facturas.pedido_id -> pedidos.
- "Ventas" sin más detalle significa **Ventas netas**. Excluye siempre pedidos Cancelados.
- Si una pregunta cruza dominios (por ejemplo ventas por ciudad de entrega o cartera por segmento),
  pasa por `pedidos` como tabla puente, o usa una dimensión de la metric view (Ciudad, Segmento y Canal existen en las tres).
- Si falta información para responder, dilo en vez de inventar.

## Métricas (usar siempre estas definiciones)

| Métrica | Metric view | Definición |
|---|---|---|
| Ventas netas | `mv_ventas` | Suma de cantidad × precio_unitario, sin pedidos Cancelados |
| Margen | `mv_ventas` | Ventas netas menos cantidad × costo |
| Despachos | `mv_logistica` | Cantidad de despachos |
| Días de entrega | `mv_logistica` | Promedio entre despacho y entrega, solo Entregado |
| Tasa de devolución | `mv_logistica` | Despachos Devuelto entre total de despachos |
| Facturación | `mv_finanzas` | Suma del valor total de las facturas |
| Cartera vencida | `mv_finanzas` | Valor de facturas Vencida |
| Cartera pendiente | `mv_finanzas` | Valor de facturas Pendiente |
| Porcentaje de cartera vencida | `mv_finanzas` | Cartera vencida entre facturación |

## Sinónimos

Cliente = comprador, cuenta · Pedido = orden, venta · Producto = referencia, SKU, artículo ·
Categoría = línea de producto · Despacho = envío, entrega · Factura = cobro ·
Días de entrega = lead time, tiempo de entrega · Cartera vencida = mora, deuda vencida ·
Margen = utilidad, rentabilidad · Cartera pendiente = por cobrar.

## SQL de ejemplo (agrégalos como "Example SQL queries")

Ventas netas y margen por canal:
```sql
SELECT Canal, MEASURE(`Ventas netas`) AS ventas, MEASURE(Margen) AS margen
FROM workspace.comercial.mv_ventas
GROUP BY ALL ORDER BY ventas DESC;
```

Días de entrega y tasa de devolución por ciudad:
```sql
SELECT Ciudad, MEASURE(`Días de entrega`) AS dias_entrega, MEASURE(`Tasa de devolución`) AS tasa_devolucion
FROM workspace.logistica.mv_logistica
GROUP BY ALL ORDER BY Ciudad;
```

Cartera vencida por segmento:
```sql
SELECT Segmento, MEASURE(`Cartera vencida`) AS cartera_vencida,
       MEASURE(`Porcentaje de cartera vencida`) AS pct_vencida
FROM workspace.finanzas.mv_finanzas
GROUP BY ALL ORDER BY cartera_vencida DESC;
```

Margen por categoría (cruza cuatro tablas, no está en una metric view):
```sql
SELECT c.nombre AS categoria,
       SUM((d.precio_unitario - pr.costo) * d.cantidad) AS margen
FROM workspace.comercial.pedidos p
JOIN workspace.comercial.pedido_detalle d USING (pedido_id)
JOIN workspace.producto.productos pr USING (producto_id)
JOIN workspace.producto.categorias c USING (categoria_id)
WHERE p.estado <> 'Cancelado'
GROUP BY 1 ORDER BY 2 DESC;
```

## Pages y Genie Ontology
Si creaste las Pages del glosario (`docs/paginas/`) y tu workspace tiene Genie Ontology, no hace falta pegarlas aquí:
Genie One las prefiere sobre lo que aprende y las cita en la respuesta.

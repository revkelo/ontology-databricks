# Instrucciones para el espacio Genie

Crea un espacio Genie sobre las 7 tablas de `ontology_lab` (comercial, producto, logistica, finanzas)
y pega lo siguiente en **Instructions**.

## Instrucciones generales (texto)

- Responde en español. Los valores monetarios están en pesos colombianos (COP).
- Los datos se organizan por dominio: comercial (clientes, ventas), producto (catálogo),
  logística (despachos) y finanzas (facturación). Cada tabla tiene los tags `dominio` y `subdominio`.
- Para unir tablas usa las llaves: pedidos.cliente_id -> clientes; pedido_detalle.pedido_id -> pedidos;
  pedido_detalle.producto_id -> productos; productos.categoria_id -> categorias;
  despachos.pedido_id -> pedidos; facturas.pedido_id -> pedidos.
- "Ventas" sin más detalle significa **Ventas netas** (ver métricas). Excluye siempre pedidos Cancelados.
- Si una pregunta cruza dominios (por ejemplo ventas por ciudad de entrega o cartera por segmento),
  pasa por `pedidos` como tabla puente.
- Si falta información para responder, dilo en vez de inventar.

## Métricas (usar siempre estas definiciones)

| Métrica | Definición | SQL |
|---|---|---|
| Ventas netas | Suma de cantidad × precio_unitario, sin pedidos Cancelados | `SUM(d.cantidad * d.precio_unitario) FILTER (WHERE p.estado <> 'Cancelado')` |
| Margen | Ventas netas menos cantidad × costo | `SUM((d.precio_unitario - pr.costo) * d.cantidad) FILTER (WHERE p.estado <> 'Cancelado')` |
| Días de entrega | Promedio entre despacho y entrega, solo Entregado | `AVG(DATEDIFF(fecha_entrega, fecha_despacho)) FILTER (WHERE estado_entrega = 'Entregado')` |
| Cartera vencida | Valor de facturas Vencidas | `SUM(valor_total) FILTER (WHERE estado_pago = 'Vencida')` |

## Sinónimos

Cliente = comprador, cuenta · Pedido = orden, venta · Producto = referencia, SKU, artículo ·
Categoría = línea de producto · Despacho = envío, entrega · Factura = cobro, cartera.

## SQL de ejemplo (agrégalos como "Example SQL queries")

Ventas netas por mes:
```sql
SELECT date_trunc('month', p.fecha_pedido) AS mes,
       SUM(d.cantidad * d.precio_unitario) AS ventas_netas
FROM ontology_lab.comercial.pedidos p
JOIN ontology_lab.comercial.pedido_detalle d USING (pedido_id)
WHERE p.estado <> 'Cancelado'
GROUP BY 1 ORDER BY 1;
```

Margen por categoría:
```sql
SELECT c.nombre AS categoria,
       SUM((d.precio_unitario - pr.costo) * d.cantidad) AS margen
FROM ontology_lab.comercial.pedidos p
JOIN ontology_lab.comercial.pedido_detalle d USING (pedido_id)
JOIN ontology_lab.producto.productos pr USING (producto_id)
JOIN ontology_lab.producto.categorias c USING (categoria_id)
WHERE p.estado <> 'Cancelado'
GROUP BY 1 ORDER BY 2 DESC;
```

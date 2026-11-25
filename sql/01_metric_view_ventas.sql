-- Metric view de ventas del taller. Requiere las tablas del notebook 01 y un SQL warehouse (serverless).
-- Define la métrica una sola vez: Genie, dashboards y SQL usan el mismo cálculo.
CREATE OR REPLACE VIEW workspace.comercial.mv_ventas
WITH METRICS
LANGUAGE YAML
AS $$
version: 1.1
comment: Ventas del laboratorio
source: workspace.comercial.pedido_detalle
joins:
  - name: p
    source: workspace.comercial.pedidos
    'on': source.pedido_id = p.pedido_id
  - name: pr
    source: workspace.producto.productos
    'on': source.producto_id = pr.producto_id
filter: p.estado <> 'Cancelado'
dimensions:
  - name: Mes
    expr: DATE_TRUNC('MONTH', p.fecha_pedido)
  - name: Canal
    expr: p.canal
measures:
  - name: Ventas netas
    expr: SUM(source.cantidad * source.precio_unitario)
    synonyms: ['ventas', 'ingresos']
  - name: Margen
    expr: SUM((source.precio_unitario - pr.costo) * source.cantidad)
    synonyms: ['utilidad', 'rentabilidad']
$$;

-- Prueba: ventas netas y margen por canal
SELECT Canal, MEASURE(`Ventas netas`) AS ventas, MEASURE(Margen) AS margen
FROM workspace.comercial.mv_ventas
GROUP BY ALL
ORDER BY ventas DESC;

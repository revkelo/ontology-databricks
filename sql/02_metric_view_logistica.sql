-- Metric view de logística del taller. Requiere las tablas del notebook 01.
-- El origen es una consulta que une despachos, pedidos y clientes, así el YAML no necesita joins anidados.
CREATE OR REPLACE VIEW workspace.logistica.mv_logistica
WITH METRICS
LANGUAGE YAML
AS $$
version: 1.1
comment: Entregas del laboratorio
source: |
  SELECT ds.despacho_id, ds.fecha_despacho, ds.fecha_entrega, ds.estado_entrega,
         p.canal, cl.ciudad, cl.segmento
  FROM workspace.logistica.despachos ds
  JOIN workspace.comercial.pedidos p ON ds.pedido_id = p.pedido_id
  JOIN workspace.comercial.clientes cl ON p.cliente_id = cl.cliente_id
dimensions:
  - name: Ciudad
    expr: ciudad
  - name: Canal
    expr: canal
  - name: Segmento
    expr: segmento
  - name: Estado de entrega
    expr: estado_entrega
  - name: Mes de despacho
    expr: DATE_TRUNC('MONTH', fecha_despacho)
measures:
  - name: Despachos
    expr: COUNT(1)
    synonyms: ['envíos', 'entregas']
  - name: Días de entrega
    expr: AVG(DATEDIFF(fecha_entrega, fecha_despacho)) FILTER (WHERE estado_entrega = 'Entregado')
    synonyms: ['lead time', 'tiempo de entrega']
  - name: Tasa de devolución
    expr: COUNT(1) FILTER (WHERE estado_entrega = 'Devuelto') / COUNT(1)
    synonyms: ['devoluciones', 'porcentaje de devueltos']
$$;

-- Prueba: días de entrega y tasa de devolución por ciudad
SELECT Ciudad, MEASURE(`Despachos`) AS despachos, MEASURE(`Días de entrega`) AS dias_entrega,
       MEASURE(`Tasa de devolución`) AS tasa_devolucion
FROM workspace.logistica.mv_logistica
GROUP BY ALL
ORDER BY Ciudad;

-- Metric view de finanzas del taller. Requiere las tablas del notebook 01.
-- El origen es una consulta que une facturas, pedidos y clientes, así el YAML no necesita joins anidados.
CREATE OR REPLACE VIEW workspace.finanzas.mv_finanzas
WITH METRICS
LANGUAGE YAML
AS $$
version: 1.1
comment: Facturación y cartera del laboratorio
source: |
  SELECT f.factura_id, f.fecha_factura, f.valor_total, f.estado_pago,
         p.canal, cl.segmento, cl.ciudad
  FROM workspace.finanzas.facturas f
  JOIN workspace.comercial.pedidos p ON f.pedido_id = p.pedido_id
  JOIN workspace.comercial.clientes cl ON p.cliente_id = cl.cliente_id
dimensions:
  - name: Segmento
    expr: segmento
  - name: Ciudad
    expr: ciudad
  - name: Canal
    expr: canal
  - name: Estado de pago
    expr: estado_pago
  - name: Mes de factura
    expr: DATE_TRUNC('MONTH', fecha_factura)
measures:
  - name: Facturación
    expr: SUM(valor_total)
    synonyms: ['facturado', 'valor facturado']
  - name: Facturas
    expr: COUNT(1)
    synonyms: ['cantidad de facturas']
  - name: Cartera vencida
    expr: SUM(valor_total) FILTER (WHERE estado_pago = 'Vencida')
    synonyms: ['mora', 'deuda vencida']
  - name: Cartera pendiente
    expr: SUM(valor_total) FILTER (WHERE estado_pago = 'Pendiente')
    synonyms: ['por cobrar']
  - name: Porcentaje de cartera vencida
    expr: SUM(valor_total) FILTER (WHERE estado_pago = 'Vencida') / SUM(valor_total)
    synonyms: ['mora relativa']
$$;

-- Prueba: facturación y cartera vencida por segmento
SELECT Segmento, MEASURE(`Facturación`) AS facturacion, MEASURE(`Cartera vencida`) AS cartera_vencida,
       MEASURE(`Porcentaje de cartera vencida`) AS pct_vencida
FROM workspace.finanzas.mv_finanzas
GROUP BY ALL
ORDER BY Segmento;

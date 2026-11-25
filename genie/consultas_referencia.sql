-- Consultas de referencia: la respuesta correcta de cada pregunta de genie/preguntas_prueba.md.
-- Ejecútalas en el SQL Editor y compara el resultado con lo que responde Genie (ronda 1 y ronda 2).
-- Todas usan el catálogo workspace.

-- 1. ¿Cuáles fueron las ventas netas del año?
SELECT SUM(d.cantidad * d.precio_unitario) AS ventas_netas
FROM workspace.comercial.pedidos p JOIN workspace.comercial.pedido_detalle d USING (pedido_id)
WHERE p.estado <> 'Cancelado';

-- 2. ¿Cuántos clientes hay por segmento?
SELECT segmento, COUNT(*) AS clientes FROM workspace.comercial.clientes GROUP BY segmento;

-- 3. ¿Cuáles son las 5 categorías con más margen?
SELECT c.nombre, SUM((d.precio_unitario - pr.costo) * d.cantidad) AS margen
FROM workspace.comercial.pedidos p
JOIN workspace.comercial.pedido_detalle d USING (pedido_id)
JOIN workspace.producto.productos pr USING (producto_id)
JOIN workspace.producto.categorias c USING (categoria_id)
WHERE p.estado <> 'Cancelado' GROUP BY c.nombre ORDER BY margen DESC LIMIT 5;

-- 4. ¿Cuál es el tiempo promedio de entrega por ciudad del cliente?
SELECT cl.ciudad, ROUND(AVG(DATEDIFF(ds.fecha_entrega, ds.fecha_despacho)), 2) AS dias
FROM workspace.logistica.despachos ds
JOIN workspace.comercial.pedidos p USING (pedido_id)
JOIN workspace.comercial.clientes cl USING (cliente_id)
WHERE ds.estado_entrega = 'Entregado' GROUP BY cl.ciudad;

-- 5. ¿Cuánta cartera vencida tiene el segmento Corporativo?
SELECT SUM(f.valor_total) AS cartera_vencida
FROM workspace.finanzas.facturas f
JOIN workspace.comercial.pedidos p USING (pedido_id)
JOIN workspace.comercial.clientes cl USING (cliente_id)
WHERE f.estado_pago = 'Vencida' AND cl.segmento = 'Corporativo';

-- 6. ¿Qué canal vende más en Medellín?
SELECT p.canal, SUM(d.cantidad * d.precio_unitario) AS ventas
FROM workspace.comercial.pedidos p
JOIN workspace.comercial.pedido_detalle d USING (pedido_id)
JOIN workspace.comercial.clientes cl USING (cliente_id)
WHERE cl.ciudad = 'Medellín' AND p.estado <> 'Cancelado' GROUP BY p.canal ORDER BY ventas DESC;

-- 7. Muéstrame los pedidos devueltos y su valor facturado
SELECT ds.pedido_id, f.valor_total
FROM workspace.logistica.despachos ds LEFT JOIN workspace.finanzas.facturas f USING (pedido_id)
WHERE ds.estado_entrega = 'Devuelto' ORDER BY ds.pedido_id;

-- 8. ¿Cuál fue el comprador que más me compró?  (sinónimo: comprador = cliente)
SELECT cl.nombre, SUM(d.cantidad * d.precio_unitario) AS compras
FROM workspace.comercial.pedidos p
JOIN workspace.comercial.pedido_detalle d USING (pedido_id)
JOIN workspace.comercial.clientes cl USING (cliente_id)
WHERE p.estado <> 'Cancelado' GROUP BY cl.nombre ORDER BY compras DESC LIMIT 1;

-- 9. ¿Cuál es el lead time promedio?  (sinónimo: lead time = días de entrega)
SELECT ROUND(AVG(DATEDIFF(fecha_entrega, fecha_despacho)), 2) AS dias
FROM workspace.logistica.despachos WHERE estado_entrega = 'Entregado';

-- 10. ¿Cuál es el salario promedio de los clientes?
-- No existe ese dato: la respuesta correcta es decir que no hay información.

-- Verificación de los datos tras el notebook 01 (debe dar ~80 % Cerrado, ~10 % Abierto, ~10 % Cancelado)
SELECT estado, COUNT(*) AS pedidos, ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS pct
FROM workspace.comercial.pedidos GROUP BY estado;

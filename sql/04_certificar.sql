-- Certificación de los assets del taller con la etiqueta de sistema system.certification_status.
-- Requiere el privilegio ASSIGN sobre esa etiqueta gobernada (en Free Edition lo tiene el administrador).
-- Sintaxis tomada de la documentación de Databricks (certificar y deprecar datos).

-- Las 7 tablas del taller: el conjunto curado que alimenta a Genie.
SET TAG ON TABLE workspace.comercial.clientes       `system.certification_status` = `certified`;
SET TAG ON TABLE workspace.comercial.pedidos        `system.certification_status` = `certified`;
SET TAG ON TABLE workspace.comercial.pedido_detalle `system.certification_status` = `certified`;
SET TAG ON TABLE workspace.producto.productos       `system.certification_status` = `certified`;
SET TAG ON TABLE workspace.producto.categorias      `system.certification_status` = `certified`;
SET TAG ON TABLE workspace.logistica.despachos      `system.certification_status` = `certified`;
SET TAG ON TABLE workspace.finanzas.facturas        `system.certification_status` = `certified`;

-- Las metric views (mv_ventas, mv_logistica y mv_finanzas) se certifican desde la interfaz:
-- Catalog Explorer, menú de tres puntos del objeto, Assign certification, Certified, Save.

-- Verificación
SELECT schema_name, table_name, tag_name, tag_value
FROM workspace.information_schema.table_tags
WHERE tag_name = 'system.certification_status'
ORDER BY 1, 2;

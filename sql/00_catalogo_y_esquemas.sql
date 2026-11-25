-- Un esquema por dominio dentro del catálogo "workspace" (el de Databricks Free Edition).
CREATE SCHEMA IF NOT EXISTS workspace.comercial COMMENT 'Dominio comercial: clientes y ventas.';
CREATE SCHEMA IF NOT EXISTS workspace.producto  COMMENT 'Dominio producto: catálogo y categorías.';
CREATE SCHEMA IF NOT EXISTS workspace.logistica COMMENT 'Dominio logística: despachos.';
CREATE SCHEMA IF NOT EXISTS workspace.finanzas  COMMENT 'Dominio finanzas: facturación.';

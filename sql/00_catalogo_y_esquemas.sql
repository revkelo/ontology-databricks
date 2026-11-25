-- Un esquema por dominio. Ajusta el nombre del catálogo si lo cambias en ontologia.yml.
CREATE CATALOG IF NOT EXISTS ontology_lab;
CREATE SCHEMA IF NOT EXISTS ontology_lab.comercial COMMENT 'Dominio comercial: clientes y ventas.';
CREATE SCHEMA IF NOT EXISTS ontology_lab.producto  COMMENT 'Dominio producto: catálogo y categorías.';
CREATE SCHEMA IF NOT EXISTS ontology_lab.logistica COMMENT 'Dominio logística: despachos.';
CREATE SCHEMA IF NOT EXISTS ontology_lab.finanzas  COMMENT 'Dominio finanzas: facturación.';

# clientes

- **Description**: Un cliente. Una fila por cliente.
- **Tabla**: `workspace.comercial.clientes`
- **Dominio**: comercial / clientes
- **Llave primaria**: `cliente_id`

## Columnas

| Columna | Significado |
|---|---|
| `cliente_id` | Identificador único del cliente. |
| `nombre` | Nombre del cliente. |
| `segmento` | Segmento comercial: Corporativo, Pyme o Personas. |
| `ciudad` | Ciudad principal del cliente. |
| `fecha_alta` | Fecha en que se registró el cliente. |

## Relaciones

- Ninguna

## Pages relacionadas

- Cliente
- Segmento

## Sources

- `ontology/ontologia.yml`
- `notebooks/01_generar_datos.py` (datos sintéticos del taller)

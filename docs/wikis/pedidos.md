# pedidos

- **Description**: Un pedido de venta. Una fila por pedido.
- **Tabla**: `workspace.comercial.pedidos`
- **Dominio**: comercial / ventas
- **Llave primaria**: `pedido_id`

## Columnas

| Columna | Significado |
|---|---|
| `pedido_id` | Identificador único del pedido. |
| `cliente_id` | Cliente que hizo el pedido. |
| `fecha_pedido` | Fecha en que se hizo el pedido. |
| `canal` | Canal de venta: Tienda, Web o Distribuidor. |
| `estado` | Estado del pedido: Abierto, Cerrado o Cancelado. |

## Relaciones

- `cliente_id` apunta a `workspace.comercial.clientes`

## Pages relacionadas

- Pedido
- Pedido cancelado
- Canal de venta
- Ventas netas

## Sources

- `ontology/ontologia.yml`
- `notebooks/01_generar_datos.py` (datos sintéticos del taller)

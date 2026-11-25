# pedido_detalle

- **Description**: Líneas de cada pedido. Una fila por producto dentro de un pedido.
- **Tabla**: `workspace.comercial.pedido_detalle`
- **Dominio**: comercial / ventas
- **Llave primaria**: `pedido_id, producto_id`

## Columnas

| Columna | Significado |
|---|---|
| `pedido_id` | Pedido al que pertenece la línea. |
| `producto_id` | Producto vendido. |
| `cantidad` | Unidades vendidas. |
| `precio_unitario` | Precio de venta por unidad en pesos (COP). |

## Relaciones

- `pedido_id` apunta a `workspace.comercial.pedidos`
- `producto_id` apunta a `workspace.producto.productos`

## Pages relacionadas

- Pedido
- Ventas netas

## Sources

- `ontology/ontologia.yml`
- `notebooks/01_generar_datos.py` (datos sintéticos del taller)

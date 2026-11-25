# despachos

- **Description**: Despacho de un pedido. Una fila por despacho.
- **Tabla**: `workspace.logistica.despachos`
- **Dominio**: logistica / despachos
- **Llave primaria**: `despacho_id`

## Columnas

| Columna | Significado |
|---|---|
| `despacho_id` | Identificador único del despacho. |
| `pedido_id` | Pedido despachado. |
| `fecha_despacho` | Fecha en que salió el pedido. |
| `fecha_entrega` | Fecha en que llegó al cliente. Nula si aún no se entrega. |
| `estado_entrega` | Estado: En ruta, Entregado o Devuelto. |

## Relaciones

- `pedido_id` apunta a `workspace.comercial.pedidos`

## Pages relacionadas

- Despacho
- Devolución

## Sources

- `ontology/ontologia.yml`
- `notebooks/01_generar_datos.py` (datos sintéticos del taller)

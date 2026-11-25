# facturas

- **Description**: Factura emitida por un pedido. Una fila por factura.
- **Tabla**: `workspace.finanzas.facturas`
- **Dominio**: finanzas / facturacion
- **Llave primaria**: `factura_id`

## Columnas

| Columna | Significado |
|---|---|
| `factura_id` | Identificador único de la factura. |
| `pedido_id` | Pedido facturado. |
| `fecha_factura` | Fecha de emisión. |
| `valor_total` | Valor total facturado en pesos (COP). |
| `estado_pago` | Estado de pago: Pagada, Pendiente o Vencida. |

## Relaciones

- `pedido_id` apunta a `workspace.comercial.pedidos`

## Pages relacionadas

- Factura
- Cartera vencida

## Sources

- `ontology/ontologia.yml`
- `notebooks/01_generar_datos.py` (datos sintéticos del taller)

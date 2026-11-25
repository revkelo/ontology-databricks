# Pedido cancelado

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: pedido anulado
- **Description**: Pedido que no se concretó y no cuenta como venta.

## Definición

Es un pedido con `estado = 'Cancelado'`. Se excluye de las ventas netas y del margen, no se despacha y no se factura. Cualquier cálculo de ventas debe excluirlo.

## Related assets

- `workspace.comercial.pedidos`

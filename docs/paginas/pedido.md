# Pedido

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: orden, venta
- **Description**: Solicitud de compra de un cliente.

## Definición

Un pedido tiene fecha, canal, cliente y estado (Abierto, Cerrado o Cancelado). Sus líneas, una por producto, están en `pedido_detalle`. Solo los pedidos no cancelados se despachan, y solo los cerrados se facturan.

## Related assets

- `workspace.comercial.pedidos`
- `workspace.comercial.pedido_detalle`

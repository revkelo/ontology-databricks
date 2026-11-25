# Glosario de negocio del taller

Cada sección es una Page para crear en Discover (o importar con Genie Code, Bulk import pages). Las definiciones son las del ejemplo del taller.

---

## Cliente

- **Domain**: comercial/clientes
- **Owner**: (tu usuario)
- **Synonyms**: comprador, cuenta
- **Description**: Persona o empresa que le compra a la compañía.

## Definición

Un cliente se identifica por `cliente_id` y tiene un segmento (Corporativo, Pyme o Personas) y una ciudad principal. Un cliente puede hacer muchos pedidos. En las respuestas, comprador y cuenta significan cliente.

## Related assets

- `workspace.comercial.clientes`

---

## Segmento

- **Domain**: comercial/clientes
- **Owner**: (tu usuario)
- **Synonyms**: tipo de cliente
- **Description**: Clasificación comercial de un cliente.

## Definición

Hay tres segmentos: Corporativo, Pyme y Personas. El segmento es un atributo del cliente y sirve para agrupar ventas, entregas y cartera.

## Related assets

- `workspace.comercial.clientes`

---

## Pedido

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: orden, venta
- **Description**: Solicitud de compra de un cliente.

## Definición

Un pedido tiene fecha, canal, cliente y estado (Abierto, Cerrado o Cancelado). Sus líneas, una por producto, están en `pedido_detalle`. Solo los pedidos no cancelados se despachan, y solo los cerrados se facturan.

## Related assets

- `workspace.comercial.pedidos`
- `workspace.comercial.pedido_detalle`

---

## Pedido cancelado

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: pedido anulado
- **Description**: Pedido que no se concretó y no cuenta como venta.

## Definición

Es un pedido con `estado = 'Cancelado'`. Se excluye de las ventas netas y del margen, no se despacha y no se factura. Cualquier cálculo de ventas debe excluirlo.

## Related assets

- `workspace.comercial.pedidos`

---

## Canal de venta

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: canal
- **Description**: Medio por el que se hizo el pedido.

## Definición

Los canales son Tienda, Web y Distribuidor. El canal pertenece al pedido y permite comparar ventas, entregas y cartera por medio de venta.

## Related assets

- `workspace.comercial.pedidos`
- `workspace.comercial.mv_ventas`

---

## Ventas netas

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: ventas, ingresos, facturación bruta
- **Description**: Valor vendido sin contar los pedidos cancelados.

## Definición

Suma de `cantidad * precio_unitario` de las líneas de los pedidos que no están cancelados, en pesos colombianos (COP). Cuando alguien pregunta por ventas sin más detalle, se refiere a esta métrica.

## Related assets

- `workspace.comercial.mv_ventas`
- `workspace.comercial.pedidos`
- `workspace.comercial.pedido_detalle`

---

## Margen

- **Domain**: comercial/ventas
- **Owner**: (tu usuario)
- **Synonyms**: utilidad, rentabilidad
- **Description**: Lo que queda de las ventas netas después del costo del producto.

## Definición

Suma de `(precio_unitario - costo) * cantidad` de las líneas de pedidos no cancelados, en COP. El costo viene de la tabla de productos.

## Related assets

- `workspace.comercial.mv_ventas`
- `workspace.producto.productos`

---

## Producto

- **Domain**: producto/catalogo
- **Owner**: (tu usuario)
- **Synonyms**: referencia, SKU, artículo
- **Description**: Artículo del catálogo que la compañía vende.

## Definición

Un producto tiene nombre, categoría y un costo unitario en COP. Se vende en las líneas de los pedidos.

## Related assets

- `workspace.producto.productos`

---

## Categoría

- **Domain**: producto/catalogo
- **Owner**: (tu usuario)
- **Synonyms**: línea de producto
- **Description**: Grupo en el que se clasifican los productos.

## Definición

Las categorías son Pinturas, Herramientas, Acabados y Accesorios. Sirven para analizar ventas y margen por línea de producto.

## Related assets

- `workspace.producto.categorias`
- `workspace.producto.productos`

---

## Despacho

- **Domain**: logistica/despachos
- **Owner**: (tu usuario)
- **Synonyms**: envío, entrega
- **Description**: Salida de un pedido hacia el cliente.

## Definición

Hay un despacho por cada pedido no cancelado. Su estado de entrega es En ruta, Entregado o Devuelto, y la fecha de entrega solo existe cuando el pedido llegó.

## Related assets

- `workspace.logistica.despachos`
- `workspace.logistica.mv_logistica`

---

## Días de entrega

- **Domain**: logistica/despachos
- **Owner**: (tu usuario)
- **Synonyms**: lead time, tiempo de entrega
- **Description**: Tiempo que tarda un pedido en llegar desde que se despacha.

## Definición

Promedio de los días entre `fecha_despacho` y `fecha_entrega`, calculado solo sobre los despachos con estado Entregado.

## Related assets

- `workspace.logistica.mv_logistica`

---

## Devolución

- **Domain**: logistica/despachos
- **Owner**: (tu usuario)
- **Synonyms**: pedido devuelto
- **Description**: Despacho que el cliente devolvió.

## Definición

Es un despacho con `estado_entrega = 'Devuelto'`. La tasa de devolución es el número de despachos devueltos dividido entre el total de despachos.

## Related assets

- `workspace.logistica.despachos`
- `workspace.logistica.mv_logistica`

---

## Factura

- **Domain**: finanzas/facturacion
- **Owner**: (tu usuario)
- **Synonyms**: cobro
- **Description**: Documento de cobro de un pedido.

## Definición

Se emite una factura por cada pedido cerrado. Tiene fecha, valor total en COP y un estado de pago: Pagada, Pendiente o Vencida.

## Related assets

- `workspace.finanzas.facturas`
- `workspace.finanzas.mv_finanzas`

---

## Cartera vencida

- **Domain**: finanzas/facturacion
- **Owner**: (tu usuario)
- **Synonyms**: mora, deuda vencida
- **Description**: Valor facturado que el cliente no pagó a tiempo.

## Definición

Suma del valor total de las facturas con `estado_pago = 'Vencida'`. La cartera pendiente, en cambio, es la que aún está dentro del plazo.

## Related assets

- `workspace.finanzas.mv_finanzas`
- `workspace.finanzas.facturas`

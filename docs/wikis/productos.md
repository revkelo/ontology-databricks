# productos

- **Description**: Un producto del catálogo. Una fila por producto.
- **Tabla**: `workspace.producto.productos`
- **Dominio**: producto / catalogo
- **Llave primaria**: `producto_id`

## Columnas

| Columna | Significado |
|---|---|
| `producto_id` | Identificador único del producto. |
| `nombre` | Nombre del producto. |
| `categoria_id` | Categoría del producto. |
| `costo` | Costo unitario en pesos (COP). |

## Relaciones

- `categoria_id` apunta a `workspace.producto.categorias`

## Pages relacionadas

- Margen
- Producto
- Categoría

## Sources

- `ontology/ontologia.yml`
- `notebooks/01_generar_datos.py` (datos sintéticos del taller)

# Genera los SVG del deck con la piel Corona (ver diagramas/GUIA.md de la skill).
import os, sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SEMI = "'Segoe UI Semibold', 'Segoe UI', 'Selawik Semibold', 'Selawik', sans-serif"
REG = "'Segoe UI', 'Selawik', sans-serif"
MONO = "Consolas, 'Segoe UI', monospace"

MARKERS = """<defs>
<marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0 0, 10 4, 0 8" fill="#5F6B7A"/></marker>
<marker id="arrow-accent" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0 0, 10 4, 0 8" fill="#007AA6"/></marker>
</defs>"""


def head(w, h, slug, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="{slug}-title {slug}-desc">\n<title id="{slug}-title">{escape(title)}</title>\n'
            f'<desc id="{slug}-desc">{escape(desc)}</desc>\n{MARKERS}\n<rect width="100%" height="100%" fill="#FFFFFF"/>\n')


def zone(x, y, w, h, label):
    mw = 8 * len(label) + 24
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F7F9FA" stroke="#DBE3E9" stroke-width="1"/>\n'
            f'<rect x="{x+16}" y="{y-8}" width="{mw}" height="16" rx="2" fill="#FFFFFF"/>\n'
            f'<text x="{x+24}" y="{y+4}" fill="#5F6B7A" font-size="13" font-family="{SEMI}">{escape(label)}</text>\n')


def node(x, y, w, name, sub, focal=False):
    fill, stroke, sw = ("#E5F5FB", "#007AA6", "1.6") if focal else ("#FFFFFF", "#003865", "1.2")
    cx = x + w / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="68" rx="6" fill="#FFFFFF"/>\n'
            f'<rect x="{x}" y="{y}" width="{w}" height="68" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
            f'<text x="{cx}" y="{y+31}" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">{escape(name)}</text>\n'
            f'<text x="{cx}" y="{y+51}" fill="#5F6B7A" font-size="13" font-family="{REG}" text-anchor="middle">{escape(sub)}</text>\n')


def legend(items):
    s = (f'<line x1="40" y1="380" x2="1080" y2="380" stroke="#DBE3E9" stroke-width="1"/>\n'
         f'<text x="40" y="414" fill="#5F6B7A" font-size="13" font-family="{SEMI}">LEYENDA</text>\n')
    for kind, x, text in items:
        if kind == "arrow":
            s += f'<path d="M{x},410 H{x+30}" stroke="#5F6B7A" stroke-width="1.6" marker-end="url(#arrow)"/>\n'
            s += f'<text x="{x+40}" y="415" fill="#1F2933" font-size="13" font-family="{REG}">{escape(text)}</text>\n'
        else:
            s += (f'<rect x="{x}" y="401" width="30" height="18" rx="3" fill="#E5F5FB" stroke="#007AA6" stroke-width="1.2"/>\n'
                  f'<text x="{x+40}" y="415" fill="#1F2933" font-size="13" font-family="{REG}">{escape(text)}</text>\n')
    return s


# ---------- 1. Modelo del taller: 4 dominios, 7 tablas ----------
dx = 80
s = head(1120, 444, "modelo-taller", "Modelo de datos del taller por dominio",
         "Cuatro dominios (producto, comercial, logística y finanzas) con siete tablas relacionadas por llaves foráneas.")
s += zone(40 + dx, 16, 244, 324, "PRODUCTO")
s += zone(344 + dx, 16, 244, 324, "COMERCIAL")
s += zone(692 + dx, 112, 244, 124, "LOGÍSTICA")
s += zone(692 + dx, 252, 244, 88, "FINANZAS")
# flechas (antes de los nodos)
A = 'fill="none" stroke="#5F6B7A" stroke-width="1.4" marker-end="url(#arrow)"'
s += f'<path d="M{366+dx},298 H{262+dx}" {A}/>\n'                       # pedido_detalle -> productos
s += f'<path d="M{162+dx},264 V224" {A}/>\n'                             # productos -> categorias
s += f'<path d="M{466+dx},264 V224" {A}/>\n'                             # pedido_detalle -> pedidos
s += f'<path d="M{466+dx},156 V116" {A}/>\n'                             # pedidos -> clientes
s += f'<path d="M{714+dx},178 H{566+dx}" {A}/>\n'                        # despachos -> pedidos
s += (f'<path d="M{714+dx},298 H{648+dx} Q{640+dx},298 {640+dx},290 V210 Q{640+dx},202 {632+dx},202 H{566+dx}" '
      f'fill="none" stroke="#5F6B7A" stroke-width="1.4" marker-end="url(#arrow)"/>\n')  # facturas -> pedidos
# nodos
s += node(62 + dx, 156, 200, "categorias", "Una fila por categoría")
s += node(62 + dx, 264, 200, "productos", "Una fila por producto")
s += node(366 + dx, 48, 200, "clientes", "Una fila por cliente")
s += node(366 + dx, 156, 200, "pedidos", "Una fila por pedido", focal=True)
s += node(366 + dx, 264, 200, "pedido_detalle", "Una fila por línea")
s += node(714 + dx, 144, 200, "despachos", "Una fila por despacho")
s += node(714 + dx, 264, 200, "facturas", "Una fila por factura")
s += legend([("arrow", 150, "Llave foránea (FK)"), ("focal", 400, "Tabla puente entre dominios")])
s += "</svg>\n"
open(os.path.join(OUT, "modelo_taller.svg"), "w", encoding="utf-8").write(s)


# ---------- 2/3. Tarjetas de código (YAML y SQL) ----------
CW = 7.7  # ancho de carácter Consolas a 14


def code_card(name, slug, title, desc, lines, fs=14, lh=18, top=32):
    """lines: lista de (indent, [(texto, color), ...])"""
    h = 444
    s = head(740, h, slug, title, desc)
    s += '<rect x="8" y="8" width="724" height="428" rx="8" fill="#F6F8FB" stroke="#C9D3E0" stroke-width="1"/>\n'
    for i, (ind, parts) in enumerate(lines):
        y = top + i * lh
        x = 28 + ind * fs * 0.55
        spans = ""
        for j, (t, col) in enumerate(parts):
            xs = f' x="{x}"' if j == 0 else ""
            spans += f'<tspan{xs} fill="{col}">{escape(t)}</tspan>'
        s += f'<text y="{y}" font-size="{fs}" font-family="{MONO}" xml:space="preserve">{spans}</text>\n'
    s += "</svg>\n"
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)


K, V, C, S = "#003865", "#1F2933", "#5F6B7A", "#1E6B34"


def kv(ind, k, v="", vc=V):
    return (ind, [(k + ":", K)] + ([(" " + v, vc)] if v else []))


def item(ind, k, v, vc=V):
    return (ind, [("- ", C), (k + ":", K), (" " + v, vc)])


def cont(ind, k, v, vc=V):
    return (ind, [(k + ":", K), (" " + v, vc)])


yaml_lines = [
    kv(0, "version", "1.1"),
    kv(0, "comment", "Ventas del laboratorio", S),
    kv(0, "source", "workspace.comercial.pedido_detalle"),
    kv(0, "joins"),
    item(2, "name", "p"),
    cont(4, "source", "workspace.comercial.pedidos"),
    cont(4, "'on'", "source.pedido_id = p.pedido_id"),
    item(2, "name", "pr"),
    cont(4, "source", "workspace.producto.productos"),
    cont(4, "'on'", "source.producto_id = pr.producto_id"),
    kv(0, "filter", "p.estado <> 'Cancelado'"),
    kv(0, "dimensions"),
    item(2, "name", "Mes"),
    cont(4, "expr", "DATE_TRUNC('MONTH', p.fecha_pedido)"),
    item(2, "name", "Canal"),
    cont(4, "expr", "p.canal"),
    kv(0, "measures"),
    item(2, "name", "Ventas netas"),
    cont(4, "expr", "SUM(source.cantidad * source.precio_unitario)"),
    item(2, "name", "Margen"),
    cont(4, "expr", "SUM((source.precio_unitario - pr.costo) * source.cantidad)"),
]
code_card("metric_view_yaml.svg", "mv-yaml", "Definición YAML de la metric view de ventas",
          "YAML con origen, dos joins, un filtro, dos dimensiones y dos medidas.", yaml_lines, fs=16, lh=19.5, top=34)

KW = "#2E5C9A"
sql_lines = [
    (0, [("-- Consulta: ventas netas y margen por canal", C)]),
    (0, [("SELECT", KW), (" Canal,", V)]),
    (2, [("MEASURE", KW), ("(`Ventas netas`) ", V), ("AS", KW), (" ventas,", V)]),
    (2, [("MEASURE", KW), ("(Margen) ", V), ("AS", KW), (" margen", V)]),
    (0, [("FROM", KW), (" workspace.comercial.mv_ventas", V)]),
    (0, [("GROUP BY ALL", KW)]),
    (0, [("ORDER BY", KW), (" ventas ", V), ("DESC", KW), (";", V)]),
    (0, [("", V)]),
    (0, [("-- Mismas medidas, otra agrupación: por mes", C)]),
    (0, [("SELECT", KW), (" Mes,", V)]),
    (2, [("MEASURE", KW), ("(`Ventas netas`) ", V), ("AS", KW), (" ventas", V)]),
    (0, [("FROM", KW), (" workspace.comercial.mv_ventas", V)]),
    (0, [("GROUP BY ALL", KW)]),
    (0, [("ORDER BY", KW), (" Mes;", V)]),
    (0, [("", V)]),
    (0, [("-- Esto NO funciona: una metric view no admite SELECT *", C)]),
    (0, [("SELECT * FROM", "#9B2C22"), (" workspace.comercial.mv_ventas;", "#9B2C22")]),
]
code_card("metric_view_consulta.svg", "mv-consulta", "Consulta con MEASURE sobre la metric view",
          "Dos consultas con MEASURE agrupadas por canal y por mes, y un ejemplo que no funciona con SELECT estrella.", sql_lines, fs=17, lh=22, top=38)
print("SVG listos en", OUT)

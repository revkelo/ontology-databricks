# Diagramas de la versión final: problema sin/con ontología, conflicto de fuentes y familias de assets.
# Piel Corona (ver diagramas/GUIA.md de la skill). Uso: python generar_diagramas_final.py <carpeta_de_salida>
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SEMI = "'Segoe UI Semibold', 'Segoe UI', 'Selawik Semibold', 'Selawik', sans-serif"
REG = "'Segoe UI', 'Selawik', sans-serif"

DEFS = ('<defs>\n'
        '<marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
        '<polygon points="0 0, 10 4, 0 8" fill="#5F6B7A"/></marker>\n'
        '<marker id="arrow-accent" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
        '<polygon points="0 0, 10 4, 0 8" fill="#007AA6"/></marker>\n</defs>\n')


def abrir(slug, titulo, desc, w=1120):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 444" width="{w}" height="444" role="img" '
            f'aria-labelledby="{slug}-title {slug}-desc">\n<title id="{slug}-title">{escape(titulo)}</title>\n'
            f'<desc id="{slug}-desc">{escape(desc)}</desc>\n{DEFS}<rect width="100%" height="100%" fill="#FFFFFF"/>\n')


def zona(x, y, w, h, etq):
    mw = 8 * len(etq) + 24
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F7F9FA" stroke="#DBE3E9" stroke-width="1"/>\n'
            f'<rect x="{x+16}" y="{y-8}" width="{mw}" height="16" rx="2" fill="#FFFFFF"/>\n'
            f'<text x="{x+24}" y="{y+4}" fill="#5F6B7A" font-size="13" font-family="{SEMI}">{escape(etq)}</text>\n')


def nodo(x, y, w, h, nombre, sub="", estilo="normal"):
    fill, stroke, sw = {"normal": ("#FFFFFF", "#003865", "1.2"), "focal": ("#E5F5FB", "#007AA6", "1.6"),
                        "malo": ("#FBE5E3", "#9B2C22", "1.4"), "bueno": ("#E3F2E6", "#1E6B34", "1.4"),
                        "externo": ("#F7F9FA", "#A6B9C9", "1.2")}[estilo]
    cx = x + w / 2
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#FFFFFF"/>\n'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n')
    if sub:
        s += (f'<text x="{cx}" y="{y+h/2-3}" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">{escape(nombre)}</text>\n'
              f'<text x="{cx}" y="{y+h/2+17}" fill="#5F6B7A" font-size="13" font-family="{REG}" text-anchor="middle">{escape(sub)}</text>\n')
    else:
        s += f'<text x="{cx}" y="{y+h/2+6}" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">{escape(nombre)}</text>\n'
    return s


def flecha(d, acento=False, punteada=False):
    col = "#007AA6" if acento else "#5F6B7A"
    mk = "arrow-accent" if acento else "arrow"
    dash = ' stroke-dasharray="6,4"' if punteada else ""
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.4"{dash} marker-end="url(#{mk})"/>\n'


def etiqueta(x, y, texto, fondo="#FFFFFF", color="#5F6B7A"):
    w = 7 * len(texto) + 24
    return (f'<rect x="{x}" y="{y-12}" width="{w}" height="16" rx="2" fill="{fondo}"/>\n'
            f'<text x="{x+4}" y="{y}" fill="{color}" font-size="13" font-family="{SEMI}">{escape(texto)}</text>\n')


def leyenda(items, nota=None):
    s = ('<line x1="40" y1="380" x2="1080" y2="380" stroke="#DBE3E9" stroke-width="1"/>\n'
         f'<text x="40" y="414" fill="#5F6B7A" font-size="13" font-family="{SEMI}">LEYENDA</text>\n')
    x = 150
    for tipo, texto in items:
        dash = ' stroke-dasharray="6,4"' if tipo == "punteada" else ""
        s += f'<path d="M{x},410 H{x+30}" stroke="#5F6B7A" stroke-width="1.6"{dash} marker-end="url(#arrow)"/>\n'
        s += f'<text x="{x+40}" y="415" fill="#1F2933" font-size="13" font-family="{REG}">{escape(texto)}</text>\n'
        x += 40 + int(len(texto) * 6.6) + 40
    if nota:
        s += f'<text x="1080" y="415" fill="#5F6B7A" font-size="13" font-family="{REG}" text-anchor="end">{escape(nota)}</text>\n'
    return s


def guardar(nombre, svg):
    with open(os.path.join(OUT, nombre), "w", encoding="utf-8") as f:
        f.write(svg + "</svg>\n")


# ---------------------------------------------------------------- 1. Problema: la misma pregunta, tres respuestas
s = abrir("problema-ontologia", "La misma pregunta con y sin ontología",
          "Sin ontología cada área calcula distinto y salen tres cifras; con una metric view hay una sola definición y una sola cifra.")
s += zona(264, 16, 816, 200, "SIN ONTOLOGÍA")
s += zona(264, 232, 816, 140, "CON ONTOLOGÍA")
s += flecha("M224,198 H244 Q252,198 252,190 V124 Q252,116 260,116 H264")
s += flecha("M224,220 H244 Q252,220 252,228 V294 Q252,302 260,302 H264")
for y in (68, 124, 180):                      # empalme de los tres cálculos hacia un solo resultado
    s += f'<path d="M628,{y} H648" fill="none" stroke="#5F6B7A" stroke-width="1.4"/>\n'
s += '<path d="M648,68 V180" fill="none" stroke="#5F6B7A" stroke-width="1.4"/>\n'
s += flecha("M648,124 H780")
s += flecha("M628,300 H780")
s += nodo(40, 175, 184, 68, "Pregunta", "¿Cuánto vendimos?", "focal")
for y, t in ((48, "Área A: con cancelados"), (104, "Área B: neto de devoluciones"), (160, "Área C: solo pedidos cerrados")):
    s += nodo(288, y, 340, 40, t)
s += nodo(780, 90, 240, 68, "3 cifras distintas", "Nadie sabe cuál es la buena", "malo")
s += nodo(288, 266, 340, 68, "Metric view Ventas netas", "Una sola definición certificada")
s += nodo(780, 266, 240, 68, "1 cifra", "La misma para todos", "bueno")
s += leyenda([("solida", "Va a")], "Ejemplo ilustrativo: los cálculos de cada área son supuestos")
guardar("problema_ontologia.svg", s)

# ---------------------------------------------------------------- 2. Conflicto entre fuentes
s = abrir("conflicto-fuentes", "Qué pasa cuando dos fuentes chocan",
          "Genie compara la autoridad de dos definiciones en conflicto y prefiere lo modelado y certificado; si no puede decidir, pide una aclaración.")
s += zona(820, 188, 260, 160, "QUÉ PREVALECE")
s += flecha("M300,98 H430")
s += flecha("M690,98 H820", acento=True)
s += flecha("M560,132 V232", punteada=True)
s += etiqueta(338, 94, "Compara")
s += etiqueta(716, 94, "Resuelve")
s += etiqueta(572, 188, "Si hay empate")
s += nodo(40, 64, 260, 68, "Dos fuentes chocan", "Dos definiciones distintas")
s += nodo(430, 64, 260, 68, "Genie mide autoridad", "Certificación, popularidad, autor")
s += nodo(820, 64, 260, 68, "Prevalece lo modelado", "Y lo certificado", "focal")
s += nodo(430, 232, 260, 68, "Pide aclaración", "Genie pregunta al usuario", "externo")
for y, t in ((232, "Pages y metric views"), (264, "Assets certificados"), (296, "Genie Agents curados")):
    s += f'<text x="950" y="{y}" fill="#1F2933" font-size="14" font-family="{REG}" text-anchor="middle">{escape(t)}</text>\n'
s += leyenda([("solida", "Orden del proceso"), ("punteada", "Solo si no puede decidir")])
guardar("conflicto_fuentes.svg", s)

# ---------------------------------------------------------------- 3. Familias de assets
s = abrir("familias-assets", "Familias de assets en Databricks",
          "Un asset es un objeto que se descubre, gobierna y usa en Genie: datos, análisis, agentes y contenedores.")
s += (f'<rect x="40" y="16" width="1040" height="52" rx="6" fill="#E5F5FB" stroke="#007AA6" stroke-width="1.6"/>\n'
      f'<text x="560" y="49" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">'
      f'Asset: un objeto que se descubre, se gobierna y se usa en las respuestas de Genie</text>\n')
cols = [(40, "DATOS", ["Tablas", "Vistas", "Metric views"]), (305, "ANÁLISIS", ["Dashboards", "Notebooks y consultas"]),
        (570, "AGENTES", ["Genie Agents"]), (835, "CONTENEDORES", ["Catálogos y esquemas"])]
for x, etq, items in cols:
    s += zona(x, 108, 244, 212, etq)
    for i, t in enumerate(items):
        s += nodo(x + 20, 136 + i * 60, 204, 44, t)
s += (f'<text x="835" y="350" fill="#5F6B7A" font-size="13" font-family="{REG}">Pasan su dominio a lo que contienen</text>\n')
s += (f'<text x="40" y="350" fill="#5F6B7A" font-size="13" font-family="{REG}">Las Pages se organizan por dominio, '
      f'pero no son assets de datos</text>\n')
s += ('<line x1="40" y1="380" x2="1080" y2="380" stroke="#DBE3E9" stroke-width="1"/>\n'
      f'<text x="40" y="414" fill="#5F6B7A" font-size="13" font-family="{SEMI}">NOTA</text>\n'
      f'<text x="110" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Databricks no define asset de forma formal: '
      f'esta es una definición de trabajo a partir de su documentación.</text>\n')
guardar("familias_assets.svg", s)
print("ok")

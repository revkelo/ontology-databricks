# Matriz de assets x piezas de Unity Catalog semantics, con la piel Corona.
# Uso: python generar_matriz_assets.py <carpeta_de_salida>
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SEMI = "'Segoe UI Semibold', 'Segoe UI', 'Selawik Semibold', 'Selawik', sans-serif"
REG = "'Segoe UI', 'Selawik', sans-serif"

SI, NO, SD = "si", "no", "sd"
GRUPOS = [
    ("DATOS", [("Catálogos y esquemas", SI, SI, NO), ("Tablas", SI, SI, SI),
               ("Vistas", SD, SI, SI), ("Metric views", SI, SI, SI)]),
    ("ANÁLISIS", [("Dashboards", SI, SI, NO), ("Genie Agents", SI, SI, NO), ("Notebooks", SD, SI, NO)]),
    ("CONOCIMIENTO", [("Pages", SI, SI, NO)]),
]
COLS = [("Dominio", 600), ("Certificación", 790), ("Wiki (Beta)", 980)]

s = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 444" width="1120" height="444" role="img" '
     'aria-labelledby="matriz-assets-title matriz-assets-desc">\n'
     '<title id="matriz-assets-title">Qué piezas de Unity Catalog semantics aplican a cada tipo de asset</title>\n'
     '<desc id="matriz-assets-desc">Matriz de ocho tipos de asset por tres piezas: dominio, certificación y wiki.</desc>\n'
     '<rect width="100%" height="100%" fill="#FFFFFF"/>\n')


def marca(cx, cy, tipo):
    if tipo == SI:
        return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="#1E6B34"/>\n'
                f'<polygon points="{cx-6},{cy+1} {cx-4},{cy-1} {cx-1.5},{cy+1.5} {cx+4.5},{cy-4.5} {cx+6.5},{cy-2.5} {cx-1.5},{cy+5.5}" '
                f'fill="#FFFFFF"/>\n')
    if tipo == NO:
        return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="#F2F5F7" stroke="#BFCDD8" stroke-width="1.2"/>\n'
                f'<path d="M{cx-5},{cy} H{cx+5}" stroke="#8A97A5" stroke-width="2.2" stroke-linecap="round"/>\n')
    return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="#FFFFFF" stroke="#8A5A00" stroke-width="1.6" '
            f'stroke-dasharray="3,3"/>\n')


# encabezados
for nombre, cx in COLS:
    s += (f'<text x="{cx}" y="36" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" '
          f'text-anchor="middle">{escape(nombre)}</text>\n')
s += '<line x1="40" y1="52" x2="1080" y2="52" stroke="#003865" stroke-width="1.4"/>\n'

y = 58
RH = 34
for gi, (gnombre, filas) in enumerate(GRUPOS):
    gy0 = y
    for fi, (nom, d, c, w) in enumerate(filas):
        cy = y + RH / 2
        if fi % 2 == 0:
            s += f'<rect x="170" y="{y}" width="910" height="{RH}" fill="#F7F9FA"/>\n'
        s += (f'<text x="190" y="{cy+6}" fill="#1F2933" font-size="17" font-family="{REG}">{escape(nom)}</text>\n')
        for (cnom, cx), t in zip(COLS, (d, c, w)):
            s += marca(cx, cy, t)
        y += RH
    gcy = (gy0 + y) / 2
    s += (f'<text x="40" y="{gcy+5}" fill="#5F6B7A" font-size="13" font-family="{SEMI}">{escape(gnombre)}</text>\n')
    if gi < len(GRUPOS) - 1:
        s += f'<line x1="40" y1="{y+5}" x2="1080" y2="{y+5}" stroke="#DBE3E9" stroke-width="1"/>\n'
        y += 10

# leyenda
s += ('<line x1="40" y1="380" x2="1080" y2="380" stroke="#DBE3E9" stroke-width="1"/>\n'
      f'<text x="40" y="414" fill="#5F6B7A" font-size="13" font-family="{SEMI}">LEYENDA</text>\n')
s += marca(160, 410, SI) + f'<text x="180" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Sí, confirmado</text>\n'
s += marca(300, 410, NO) + f'<text x="320" y="415" fill="#1F2933" font-size="13" font-family="{REG}">No aplica</text>\n'
s += (marca(420, 410, SD) +
      f'<text x="440" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Sin dato en la documentación leída</text>\n')
s += (f'<text x="700" y="415" fill="#5F6B7A" font-size="13" font-family="{REG}">También certificables: '
      f'volúmenes, funciones, modelos y Apps</text>\n')
s += '</svg>\n'
open(os.path.join(OUT, "matriz_assets.svg"), "w", encoding="utf-8").write(s)
print("ok")

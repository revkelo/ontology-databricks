# Jerarquía de dominios (dominio, subdominio, sub-subdominio) con un asset que sube un nivel.
# Lienzo 740 x 444 (con panel de puntos). Uso: python generar_jerarquia_dominios.py <carpeta_de_salida>
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SEMI = "'Segoe UI Semibold', 'Segoe UI', 'Selawik Semibold', 'Selawik', sans-serif"
REG = "'Segoe UI', 'Selawik', sans-serif"
MONO = "Consolas, 'Segoe UI', monospace"

s = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 444" width="740" height="444" role="img" '
     'aria-labelledby="jerarquia-dom-title jerarquia-dom-desc">\n'
     '<title id="jerarquia-dom-title">Jerarquía de dominios y subdominios</title>\n'
     '<desc id="jerarquia-dom-desc">Ventas, Europa y Francia en tres niveles; una tabla etiquetada con la tag de Francia '
     'aparece en Francia y en su padre directo, Europa, pero no en Ventas.</desc>\n'
     '<defs>\n'
     '<marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
     '<polygon points="0 0, 10 4, 0 8" fill="#5F6B7A"/></marker>\n'
     '<marker id="arrow-accent" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
     '<polygon points="0 0, 10 4, 0 8" fill="#007AA6"/></marker>\n'
     '</defs>\n'
     '<rect width="100%" height="100%" fill="#FFFFFF"/>\n')

W, Y1 = 184, 56
X = [24, 264, 504]
niveles = [("NIVEL 1 · DOMINIO", "Ventas", "Ventas"),
           ("NIVEL 2 · SUBDOMINIO", "Europa", "Ventas/Europa"),
           ("NIVEL 3 · SUBDOMINIO", "Francia", "Ventas/Europa/Francia")]

# flechas primero
s += f'<path d="M{X[0]+W},90 H{X[1]}" fill="none" stroke="#5F6B7A" stroke-width="1.4" marker-end="url(#arrow)"/>\n'
s += f'<path d="M{X[1]+W},90 H{X[2]}" fill="none" stroke="#5F6B7A" stroke-width="1.4" marker-end="url(#arrow)"/>\n'
cx_fr, cx_eu = X[2] + W / 2, X[1] + W / 2
s += f'<path d="M{cx_fr:.0f},232 V124" fill="none" stroke="#007AA6" stroke-width="1.6" marker-end="url(#arrow-accent)"/>\n'
s += (f'<path d="M{X[2]},266 H{cx_eu+8:.0f} Q{cx_eu:.0f},266 {cx_eu:.0f},258 V124" fill="none" stroke="#5F6B7A" '
      f'stroke-width="1.4" stroke-dasharray="6,4" marker-end="url(#arrow)"/>\n')
# etiquetas de flecha con máscara
s += (f'<rect x="{cx_fr+8:.0f}" y="170" width="45" height="16" rx="2" fill="#FFFFFF"/>\n'
      f'<text x="{cx_fr+12:.0f}" y="182" fill="#007AA6" font-size="13" font-family="{SEMI}">Tag</text>\n')
s += (f'<rect x="{cx_eu+10:.0f}" y="176" width="136" height="16" rx="2" fill="#FFFFFF"/>\n'
      f'<text x="{cx_eu+14:.0f}" y="188" fill="#5F6B7A" font-size="13" font-family="{SEMI}">También aparece</text>\n')


def nodo(x, y, nombre, sub, mono=True, focal=False):
    fill, stroke, sw = ("#E5F5FB", "#007AA6", "1.6") if focal else ("#FFFFFF", "#003865", "1.2")
    cx = x + W / 2
    fam = MONO if mono else REG
    return (f'<rect x="{x}" y="{y}" width="{W}" height="68" rx="6" fill="#FFFFFF"/>\n'
            f'<rect x="{x}" y="{y}" width="{W}" height="68" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
            f'<text x="{cx:.0f}" y="{y+31}" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">{escape(nombre)}</text>\n'
            f'<text x="{cx:.0f}" y="{y+51}" fill="#5F6B7A" font-size="13" font-family="{fam}" text-anchor="middle">{escape(sub)}</text>\n')


for x, (etq, nom, tag) in zip(X, niveles):
    s += f'<text x="{x + W/2:.0f}" y="42" fill="#5F6B7A" font-size="13" font-family="{SEMI}" text-anchor="middle">{escape(etq)}</text>\n'
    s += nodo(x, Y1, nom, tag)
s += nodo(X[2], 232, "ventas_francia", "Tabla etiquetada", mono=False, focal=True)
s += (f'<text x="{X[0]+W/2:.0f}" y="152" fill="#5F6B7A" font-size="13" font-family="{REG}" text-anchor="middle">No recibe el asset</text>\n')

s += ('<line x1="24" y1="380" x2="716" y2="380" stroke="#DBE3E9" stroke-width="1"/>\n'
      f'<text x="24" y="414" fill="#5F6B7A" font-size="13" font-family="{SEMI}">LEYENDA</text>\n'
      '<path d="M110,410 H140" stroke="#5F6B7A" stroke-width="1.6" marker-end="url(#arrow)"/>\n'
      f'<text x="150" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Contiene</text>\n'
      '<path d="M240,410 H270" stroke="#007AA6" stroke-width="1.6" marker-end="url(#arrow-accent)"/>\n'
      f'<text x="280" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Tag aplicada al asset</text>\n'
      '<path d="M450,410 H480" stroke="#5F6B7A" stroke-width="1.6" stroke-dasharray="6,4" marker-end="url(#arrow)"/>\n'
      f'<text x="490" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Aparece en el padre directo</text>\n'
      '</svg>\n')
open(os.path.join(OUT, "jerarquia_dominios.svg"), "w", encoding="utf-8").write(s)
print("ok")

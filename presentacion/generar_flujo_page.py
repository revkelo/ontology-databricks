# Diagrama del flujo de una Page (borrador a definición oficial) con la piel Corona.
# Uso: python generar_flujo_page.py <carpeta_de_salida>
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
SEMI = "'Segoe UI Semibold', 'Segoe UI', 'Selawik Semibold', 'Selawik', sans-serif"
REG = "'Segoe UI', 'Selawik', sans-serif"
MONO = "Consolas, 'Segoe UI', monospace"

s = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 444" width="1120" height="444" role="img" '
     'aria-labelledby="flujo-page-title flujo-page-desc">\n'
     '<title id="flujo-page-title">Flujo de una Page de borrador a definición oficial</title>\n'
     '<desc id="flujo-page-desc">Cinco pasos: borrador, sugerencias, publicación, certificación y uso en Genie, '
     'con quién hace cada uno y el permiso que necesita.</desc>\n'
     '<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" '
     'markerUnits="userSpaceOnUse"><polygon points="0 0, 10 4, 0 8" fill="#5F6B7A"/></marker></defs>\n'
     '<rect width="100%" height="100%" fill="#FFFFFF"/>\n')


def zone(x, y, w, h, label):
    mw = 8 * len(label) + 24
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F7F9FA" stroke="#DBE3E9" stroke-width="1"/>\n'
            f'<rect x="{x+16}" y="{y-8}" width="{mw}" height="16" rx="2" fill="#FFFFFF"/>\n'
            f'<text x="{x+24}" y="{y+4}" fill="#5F6B7A" font-size="13" font-family="{SEMI}">{escape(label)}</text>\n')


s += zone(40, 16, 1040, 164, "PASOS")
s += zone(40, 212, 1040, 140, "QUIÉN LO HACE")

pasos = [("Borrador", "Save as draft"), ("Sugerencias", "Cambios en lotes"), ("Publicación", "Publish"),
         ("Certificación", "Assign certification"), ("Uso en Genie", "Cita la definición")]
quien = [("Consumer o dueño", "crea el borrador", None, None),
         ("Consumers", "comentan y sugieren", "cambios en lotes", None),
         ("Page manager", "publica o despublica", "MANAGE PAGES", None),
         ("Curator", "certifica o depreca", "MANAGE DISCOVER", "o MANAGE DOMAIN"),
         ("Genie One", "prefiere y cita", "la Page publicada", None)]

X0, STEP, W, Y = 56, 210, 168, 64
for k in range(4):  # flechas primero
    x1 = X0 + k * STEP + W
    s += f'<path d="M{x1},98 H{x1+42}" fill="none" stroke="#5F6B7A" stroke-width="1.4" marker-end="url(#arrow)"/>\n'
for k, (nom, sub) in enumerate(pasos):
    x = X0 + k * STEP
    focal = k == 4
    fill, stroke, sw = ("#E5F5FB", "#007AA6", "1.6") if focal else ("#FFFFFF", "#003865", "1.2")
    s += (f'<rect x="{x}" y="{Y}" width="{W}" height="68" rx="6" fill="#FFFFFF"/>\n'
          f'<rect x="{x}" y="{Y}" width="{W}" height="68" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
          f'<text x="{x+W/2}" y="{Y+31}" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">{escape(nom)}</text>\n'
          f'<text x="{x+W/2}" y="{Y+51}" fill="#5F6B7A" font-size="13" font-family="{REG}" text-anchor="middle">{escape(sub)}</text>\n')
    rol, l2, l3, l4 = quien[k]
    cx = x + W / 2
    s += f'<text x="{cx}" y="252" fill="#003865" font-size="17" font-weight="600" font-family="{SEMI}" text-anchor="middle">{escape(rol)}</text>\n'
    s += f'<text x="{cx}" y="278" fill="#1F2933" font-size="14" font-family="{REG}" text-anchor="middle">{escape(l2)}</text>\n'
    if l3:
        fam = MONO if l3.isupper() or l3.startswith("MANAGE") else REG
        col = "#5F6B7A"
        s += f'<text x="{cx}" y="302" fill="{col}" font-size="14" font-family="{fam}" text-anchor="middle">{escape(l3)}</text>\n'
    if l4:
        s += f'<text x="{cx}" y="324" fill="#5F6B7A" font-size="14" font-family="{MONO}" text-anchor="middle">{escape(l4)}</text>\n'

s += ('<line x1="40" y1="380" x2="1080" y2="380" stroke="#DBE3E9" stroke-width="1"/>\n'
      f'<text x="40" y="414" fill="#5F6B7A" font-size="13" font-family="{SEMI}">LEYENDA</text>\n'
      '<path d="M150,410 H180" stroke="#5F6B7A" stroke-width="1.6" marker-end="url(#arrow)"/>\n'
      f'<text x="190" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Pasa al siguiente paso</text>\n'
      '<rect x="364" y="401" width="30" height="18" rx="3" fill="#E5F5FB" stroke="#007AA6" stroke-width="1.2"/>\n'
      f'<text x="404" y="415" fill="#1F2933" font-size="13" font-family="{REG}">Resultado: Genie la usa</text>\n'
      '</svg>\n')
open(os.path.join(OUT, "flujo_page.svg"), "w", encoding="utf-8").write(s)
print("ok")

#!/usr/bin/env python3
"""Genera, a partir de la ontología, el contenido para Discover.

Entrada : ontology/ontologia.yml y ontology/glosario.yml
Salida  : docs/paginas/<termino>.md      una Page por término de negocio
          docs/paginas/_todas_las_paginas.md   todas juntas (para Bulk import pages con Genie Code)
          docs/wikis/<tabla>.md          un wiki por tabla

Uso:  python herramientas/generar_paginas.py
Valida que cada Page apunte a un dominio, un subdominio y unos assets que existan.
"""
import os
import re
import sys
import unicodedata

import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VISTAS = {"mv_ventas": "comercial", "mv_logistica": "logistica", "mv_finanzas": "finanzas"}


def slug(texto):
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def cargar(ruta):
    with open(os.path.join(RAIZ, ruta), encoding="utf-8") as f:
        return yaml.safe_load(f)


onto = cargar("ontology/ontologia.yml")
glosario = cargar("ontology/glosario.yml")["paginas"]
cat = onto["catalogo"]
entidades = onto["entidades"]

# ---- validación
activos_validos = {f"{cat}.{e['dominio']}.{n}" for n, e in entidades.items()}
activos_validos |= {f"{cat}.{d}.{v}" for v, d in VISTAS.items()}
errores = []
vistos = set()
for p in glosario:
    t = p["termino"]
    if t in vistos:
        errores.append(f"término repetido: {t}")
    vistos.add(t)
    dom = onto["dominios"].get(p["dominio"])
    if dom is None:
        errores.append(f"{t}: dominio inexistente {p['dominio']}")
    elif p["subdominio"] not in dom["subdominios"]:
        errores.append(f"{t}: subdominio inexistente {p['subdominio']}")
    for a in p["activos"]:
        if a not in activos_validos:
            errores.append(f"{t}: asset inexistente {a}")
if errores:
    sys.exit("Errores en el glosario:\n  - " + "\n  - ".join(errores))

# ---- Pages
os.makedirs(os.path.join(RAIZ, "docs", "paginas"), exist_ok=True)
for viejo in os.listdir(os.path.join(RAIZ, "docs", "paginas")):
    if viejo.endswith(".md"):
        os.remove(os.path.join(RAIZ, "docs", "paginas", viejo))


def cuerpo_page(p):
    dominio_tag = p["dominio"] if not p.get("subdominio") else f"{p['dominio']}/{p['subdominio']}"
    return (f"# {p['termino']}\n\n"
            f"- **Domain**: {dominio_tag}\n"
            f"- **Owner**: (tu usuario)\n"
            f"- **Synonyms**: {', '.join(p['sinonimos'])}\n"
            f"- **Description**: {p['descripcion']}\n\n"
            f"## Definición\n\n{p['definicion']}\n\n"
            f"## Related assets\n\n" + "\n".join(f"- `{a}`" for a in p["activos"]) + "\n")


todas = ["# Glosario de negocio del taller\n\nCada sección es una Page para crear en Discover (o importar con Genie Code, "
         "Bulk import pages). Las definiciones son las del ejemplo del taller.\n"]
for p in glosario:
    texto = cuerpo_page(p)
    with open(os.path.join(RAIZ, "docs", "paginas", slug(p["termino"]) + ".md"), "w", encoding="utf-8") as f:
        f.write(texto)
    todas.append("\n---\n\n" + texto.replace("# ", "## ", 1))
with open(os.path.join(RAIZ, "docs", "paginas", "_todas_las_paginas.md"), "w", encoding="utf-8") as f:
    f.write("".join(todas))

# ---- Wikis (uno por tabla)
os.makedirs(os.path.join(RAIZ, "docs", "wikis"), exist_ok=True)
for viejo in os.listdir(os.path.join(RAIZ, "docs", "wikis")):
    if viejo.endswith(".md"):
        os.remove(os.path.join(RAIZ, "docs", "wikis", viejo))
for nombre, e in entidades.items():
    ref = f"{cat}.{e['dominio']}.{nombre}"
    cols = "\n".join(f"| `{c}` | {d} |" for c, d in e["columnas"].items())
    fks = "\n".join(
        f"- `{', '.join(fk['columnas'])}` apunta a `{cat}.{entidades[fk['referencia']]['dominio']}.{fk['referencia']}`"
        for fk in e.get("fks", [])) or "- Ninguna"
    paginas = [p["termino"] for p in glosario if ref in p["activos"]]
    pag = "\n".join(f"- {t}" for t in paginas) or "- Ninguna"
    texto = (f"# {nombre}\n\n"
             f"- **Description**: {e['descripcion']}\n"
             f"- **Tabla**: `{ref}`\n"
             f"- **Dominio**: {e['dominio']} / {e['subdominio']}\n"
             f"- **Llave primaria**: `{', '.join(e['pk'])}`\n\n"
             f"## Columnas\n\n| Columna | Significado |\n|---|---|\n{cols}\n\n"
             f"## Relaciones\n\n{fks}\n\n"
             f"## Pages relacionadas\n\n{pag}\n\n"
             f"## Sources\n\n- `ontology/ontologia.yml`\n- `notebooks/01_generar_datos.py` (datos sintéticos del taller)\n")
    with open(os.path.join(RAIZ, "docs", "wikis", nombre + ".md"), "w", encoding="utf-8") as f:
        f.write(texto)

print(f"{len(glosario)} Pages y {len(entidades)} wikis generados.")

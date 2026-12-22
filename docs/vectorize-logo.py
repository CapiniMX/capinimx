#!/usr/bin/env python3
"""Vectoriza el icono del logo CAPINI (manos + cerebro rosa) a SVG con potrace.

Por que: el PNG oficial (500x500) no alcanza para una lona de 3 m -- al
escalarlo a 375 mm reales queda en ~34 DPI y se ve borroso. potrace convierte
los tres planos de color planos de la marca en paths vectoriales, nitidos a
cualquier resolucion.

Detalle clave de potrace:
  - espera NEGRO = figura (yo guardaba blanco = figura, por eso salia negro)
  - su SVG envuelve los paths en <g transform="translate(0,H) scale(s,-s)">
    que hay que conservar: sin el, las curvas salen volteadas y fuera de lugar

Salida:
  assets/logo/capini-icono.svg         (icono a color)
  assets/logo/capini-icono-blanco.svg  (silueta monocroma)
"""
import os
import re
import subprocess

import numpy as np
from PIL import Image

ROOT = "/Users/cristianbarajas/clawd/repos/capinimx"
SRC = os.path.join(ROOT, "assets/logo/capini-logo-transparent.png")
TMP = "/tmp/capini-vector"
OUT = os.path.join(ROOT, "assets/logo/capini-icono.svg")
OUT_W = os.path.join(ROOT, "assets/logo/capini-icono-blanco.svg")

os.makedirs(TMP, exist_ok=True)

im = Image.open(SRC).convert("RGBA")
bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
bg.alpha_composite(im)
rgb = np.array(bg.convert("RGB")).astype(int)
R, G, B = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]

rosa = (R > 230) & (G < 170) & (B > 105) & (B < 195) & (R > G + 55)
piel = (R > 238) & (G > 192) & (G < 238) & (B > 180) & (B < 228) & (R > G + 18)
negro = (R < 95) & (G < 95) & (B < 95)

region = (rosa | piel | negro).copy()
region[:250, :] = False
region[470:, :] = False
region[:, :100] = False
region[:, 400:] = False
ys, xs = np.nonzero(region)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
PAD = 10
RX0, RX1, RY0, RY1 = x0 - PAD, x1 + PAD, y0 - PAD, y1 + PAD
VW, VH = RX1 - RX0, RY1 - RY0
print("icono: x %d-%d  y %d-%d  -> viewBox %dx%d" % (x0, x1, y0, y1, VW, VH))


def potrace_paths(mask, name):
    """mascara binaria (True=figura) -> (paths, transform) en coordenadas del viewBox."""
    pbm = os.path.join(TMP, name + ".pbm")
    svg = os.path.join(TMP, name + ".svg")
    # potrace: negro = figura -> invertimos la mascara
    Image.fromarray((255 - (mask * 255).astype(np.uint8))).save(pbm)
    subprocess.run(
        ["potrace", "-b", "svg", "-a", "1.0", "-O", "0.25", "-o", svg, pbm],
        check=True, capture_output=True,
    )
    with open(svg, encoding="utf-8") as f:
        data = f.read()
    ds = re.findall(r'<path d="([^"]+)"', data)
    m = re.search(r'<g transform="([^"]+)"', data)
    # el transform de potrace es imprescindible: sus coordenadas van
    # multiplicadas x10 con la Y volteada
    return ds, (m.group(1) if m else None)


def rellenar(mask):
    for _ in range(4):
        p = np.pad(mask, 1, mode="constant")
        mask = mask | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    return mask


COLORES = [("rosa", rosa, "#FF7B96"), ("piel", piel, "#FDDCCC"), ("negro", negro, "#161918")]

capas = []
for nombre, mascara, color in COLORES:
    mm = rellenar(mascara[RY0:RY1, RX0:RX1].copy())
    ds, transform = potrace_paths(mm, nombre)
    print("%s: %d path(s)" % (nombre, len(ds)))
    capas.append((nombre, color, ds, transform))

svg = []
svg.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
           % (VW, VH, VW, VH))
svg.append("  <title>CAPINI - manos sosteniendo un cerebro</title>")
# el negro al final para que el contorno tape los rellenos
for nombre, color, ds, transform in sorted(capas, key=lambda c: c[0] == "negro"):
    svg.append('  <g transform="%s">' % transform)
    for d in ds:
        svg.append('    <path fill="%s" d="%s"/>' % (color, d))
    svg.append("  </g>")
svg.append("</svg>")
with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(svg) + "\n")
print("escrito", OUT)

# --- silueta monocroma -----------------------------------------------------
mm = rellenar((rosa | piel | negro)[RY0:RY1, RX0:RX1].copy())
ds, transform = potrace_paths(mm, "mono")
svgw = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">'
        % (VW, VH, VW, VH),
        "  <title>CAPINI - icono monocromo</title>",
        '  <g transform="%s">' % transform]
for d in ds:
    svgw.append('    <path fill="#FFFFFF" d="%s"/>' % d)
svgw.append("  </g>")
svgw.append("</svg>")
with open(OUT_W, "w", encoding="utf-8") as f:
    f.write("\n".join(svgw) + "\n")
print("escrito", OUT_W)

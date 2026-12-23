#!/usr/bin/env python3
"""Mide la tinta de cada página del interior y falla si algo sale de la caja.

Uso: margenes.py <interior.pdf> <margen interior> <margen exterior>   (pulgadas)

El log de LaTeX no avisa cuando una figura girada invade el margen; esto sí.
Se rasteriza a 100 ppp y se tolera 0,03" (el recorte óptico de las letras). Los
márgenes superior e inferior se miden contra los 0,5" que exige Lulu.
"""
import glob, os, subprocess, sys, tempfile
from PIL import Image
pdf, interior, exterior = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
R, TOL = 100, 0.03
fuera, menor = [], [9.0] * 4
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['pdftoppm', '-r', str(R), '-gray', pdf, d + '/p'], check=True)
    hojas = sorted(glob.glob(d + '/p-*.pgm'))
    if not hojas:
        sys.exit('margenes: no pude rasterizar ' + pdf)
    for n, h in enumerate(hojas, 1):
        im = Image.open(h)
        caja = im.point(lambda v: 255 * (v < 215)).getbbox()
        if not caja:
            continue
        izq, sup, der, inf = caja[0] / R, caja[1] / R, (im.width - caja[2]) / R, (im.height - caja[3]) / R
        m = (izq, der, sup, inf) if n % 2 else (der, izq, sup, inf)   # impar = recto: lomo a la izquierda
        menor = [min(a, b) for a, b in zip(menor, m)]
        if m[0] < interior - TOL or m[1] < exterior - TOL or min(m[2:]) < 0.5:
            fuera.append('p. %d (int %.2f · ext %.2f · sup %.2f · inf %.2f)' % ((n,) + m))
print('  margen menor medido: interior %.2f · exterior %.2f · superior %.2f · inferior %.2f pulgadas' % tuple(menor))
if fuera:
    sys.exit('✗ tinta fuera de la caja: ' + '; '.join(fuera))

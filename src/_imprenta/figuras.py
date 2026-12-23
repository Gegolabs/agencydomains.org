#!/usr/bin/env python3
"""Prepara las figuras de un libro para imprenta.

Uso: figuras.py <fuente.md> <directorio de salida> <raíz> [<raíz>...] [--girar=a06,g33]

Por cada imagen del Markdown escribe una copia opaca (Lulu pide las
transparencias acopladas), en RGB, sin el margen blanco que traen las láminas
de pantalla —así el dibujo aprovecha la caja—, y reescribe la ruta. Las
figuras de --girar (prefijos, o «todas») van giradas a página completa
(sidewaysfigure): el rótulo más chico de estas láminas, de 9 a 11 px sobre 1600,
queda cerca de 2 pt al ancho de la caja y cerca de 3,5 pt girado.
Los originales no se tocan.
"""
import os, re, subprocess, sys
from PIL import Image, ImageChops
args = [a for a in sys.argv[1:] if not a.startswith('--')]
girar = next((a[8:].split(',') for a in sys.argv if a.startswith('--girar=')), [])
girar = [g for g in girar if g]
src, out, raices = args[0], args[1], args[2:]
os.makedirs(out, exist_ok=True)
s = open(src, encoding='utf-8').read()
halladas = set()

def prepara(ruta):
    f = next((p for r in raices if os.path.isfile(p := os.path.join(r, ruta))), None)
    if not f:
        sys.exit('figuras: no hallo %s en %s' % (ruta, raices))
    im = Image.open(f).convert('RGBA')
    b = Image.new('RGBA', im.size, 'white'); b.alpha_composite(im); b = b.convert('RGB')
    caja = ImageChops.difference(b, Image.new('RGB', b.size, 'white')).convert('L').point(lambda v: 255 * (v > 6)).getbbox()
    if caja:
        x0, y0, x1, y1 = caja; m = 6
        b = b.crop((max(0, x0 - m), max(0, y0 - m), min(b.width, x1 + m), min(b.height, y1 + m)))
    d = os.path.join(os.path.abspath(out), os.path.basename(f))
    b.save(d, dpi=(300, 300))
    return d

def fig(m):
    pie, d = m['pie'], prepara(m['ruta'])
    clave = 'todas' if 'todas' in girar else next((g for g in girar if os.path.basename(d).startswith(g)), None)
    if not clave:
        return '![%s](%s)' % (pie, d)
    halladas.add(clave)
    tex = subprocess.run(['pandoc', '-t', 'latex'], input=pie, text=True, capture_output=True, check=True).stdout.strip()
    return ('```{=latex}\n\\begin{sidewaysfigure}[p]\\centering\n'
            '\\includegraphics[width=\\textheight,height=\\dimexpr\\imprAncho-46pt\\relax,keepaspectratio]{%s}\n'
            '\\caption{%s}\n\\end{sidewaysfigure}\n```' % (d, tex))

s, n = re.subn(r'^!\[(?P<pie>.*)\]\((?P<ruta>[^)\s]+)\)[ \t]*$', fig, s, flags=re.M)
if set(girar) - halladas:
    sys.exit('figuras: no hallé para girar %s' % (set(girar) - halladas))
open(src, 'w', encoding='utf-8').write(s)
print('  figuras: %d preparadas, %d giradas' % (n, len(halladas)))

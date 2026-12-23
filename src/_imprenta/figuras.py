#!/usr/bin/env python3
"""Prepara las figuras de un libro para imprenta.

Uso: figuras.py <fuente.md> <directorio de salida> <raíz> [<raíz>...] [--girar=a06,g33]

Si junto a la carpeta de la figura hay una variante de imprenta
(figuras-imprenta/<figura>.png, la hace figuras-render.py) se usa esa, a su
tamaño exacto; una segunda parte (<figura>-2.png) sigue en la página siguiente
como continuación de la misma figura. Las variantes no se recortan ni se giran.

Por cada imagen del Markdown sin variante escribe una copia opaca (Lulu pide las
transparencias acopladas), en RGB, sin el margen blanco que traen las láminas
de pantalla —así el dibujo aprovecha la caja—, y reescribe la ruta. Las
figuras de --girar (prefijos, o «todas») van giradas a página completa
(sidewaysfigure).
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

variantes = []

def halla(ruta):
    f = next((p for r in raices if os.path.isfile(p := os.path.join(r, ruta))), None)
    if not f:
        sys.exit('figuras: no hallo %s en %s' % (ruta, raices))
    return f

def variante(f):
    """[(ruta absoluta, ancho en pulgadas)] de la variante de imprenta y su segunda parte."""
    base = os.path.join(os.path.dirname(f), '..', 'figuras-imprenta', os.path.splitext(os.path.basename(f))[0])
    r = []
    for p in (base + '.png', base + '-2.png'):
        if os.path.isfile(p):
            with Image.open(p) as im:
                r.append((os.path.abspath(p), im.width / im.info['dpi'][0]))
    return r

def prepara(f):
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
    pie, f = m['pie'], halla(m['ruta'])
    v = variante(f)
    if v:
        if any(os.path.basename(f).startswith(g) for g in girar): sys.exit('figuras: %s tiene variante de imprenta; no se gira' % f)
        variantes.append(f)
        r = '![%s](%s){width=%.3fin}' % (pie, *v[0])
        for p, w in v[1:]:
            r += ('\n\n```{=latex}\n\\begin{figure}\n\\ContinuedFloat\\centering\n\\includegraphics[width=%.3fin,height=\\textheight]{%s}\n'
                  '\\caption[]{(continuación)}\n\\end{figure}\n```' % (w, p))
        return r
    d = prepara(f)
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
print('  figuras: %d · %d con variante de imprenta · %d giradas' % (n, len(variantes), len(halladas)))

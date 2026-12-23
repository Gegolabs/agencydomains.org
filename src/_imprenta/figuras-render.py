#!/usr/bin/env python3
"""Compone y renderiza las variantes de imprenta de las figuras (6×9 pulgadas).

Uso: figuras-render.py <muerte|rte|aura|agencydomains> [figura ...]

La variante NO copia el texto de la figura: lee el HTML de pantalla
(figuras-fuente/<figura>.html), lo lleva al tamaño del papel (1 px de CSS =
1 punto impreso) y le aplica la hoja figuras-fuente-imprenta/<figura>.css, que
solo recompone. Así una corrección de texto en la fuente de pantalla llega sola
al papel. Si existe figuras-fuente-imprenta/<figura>.html, se usa ese HTML tal
cual (dibujos que no se dejan recomponer con CSS). Una hoja <figura>-2.css
produce la segunda parte de una figura partida en dos páginas.

En la primera línea de la hoja: /* ancho: 500 */ pide una figura apaisada de
500 puntos (irá girada a página completa).

Guardias, por figura: rótulo menor ≥ 6 pt, alto que quepa en la página con su
pie, ningún texto cortado o fuera de su recuadro, ningún texto encima de otro y
(entre todas las partes) las mismas palabras que la figura de pantalla.
Requiere playwright con Chromium y las tipografías de src/_fonts/ instaladas.
"""
import collections, io, os, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright

PPP = 600                       # Lulu: de 300 a 600
MIN_PT, ALTO_MAX = 6.0, 478     # alto de caja menos el pie de la figura
LIBROS = {                      # ancho de caja en puntos, dir de las figuras
    'muerte': (343, 'muerte'), 'rte': (343, 'rte'),
    'aura': (316, 'aura/specs'), 'agencydomains': (307, 'agencydomains')}
AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(AQUI)
Z = 4                           # se compone a 4× y se captura a 1/4: Chromium redondea la línea base a píxeles
K = 0.42                        # escala de márgenes, rellenos y filetes
# cuerpo en pantalla (px, lienzo de 1600) → cuerpo impreso (pt)
CUERPOS = [(11.9, 7), (12.9, 7.2), (13.9, 7.5), (14.9, 7.8), (16.9, 8.2), (18.9, 8.8), (20.9, 9.4),
           (24.9, 10.4), (30.9, 11.5), (40, 13), (999, 18)]

def a_papel(css):
    def cuerpo(m):
        v = float(m[1]); return 'font-size:%spx' % next(p for t, p in CUERPOS if v <= t)
    def largo(m):
        v = float(m[1]) * K
        return '%.2fpx' % (v if v == 0 or abs(v) >= .5 else .5 * (1 if v > 0 else -1))
    guardados = []
    def guarda(m): guardados.append(cuerpo(m)); return '\x00%d\x00' % (len(guardados) - 1)
    css = re.sub(r'font-size:\s*([\d.]+)px', guarda, css)
    css = re.sub(r'min-height:[^;}"]+', 'min-height:0', css)
    css = re.sub(r'(-?[\d.]+)px', largo, css)
    css = re.sub(r'line-height:\s*1\.[3-9]\d*', 'line-height:1.28', css)
    return re.sub('\x00(\\d+)\x00', lambda m: guardados[int(m[1])], css)

def por_z(css):
    """Puntos → píxeles de composición. En unidades propias de un SVG se escribe PX, que no se escala."""
    return re.sub(r'(-?[\d.]+)px', lambda m: '%gpx' % (float(m[1]) * Z), css)

def propio(ruta):
    """Un HTML de imprenta ya escrito en puntos."""
    s = open(ruta, encoding='utf-8').read()
    s = re.sub(r'(<style>)(.*?)(</style>)', lambda m: m[1] + por_z(m[2]) + m[3], s, flags=re.S)
    return re.sub(r'style="([^"]*)"', lambda m: 'style="%s"' % por_z(m[1]), s)

def componer(fuente, hoja, ancho):
    """El HTML de pantalla, con sus estilos llevados a papel y la hoja encima."""
    s = open(fuente, encoding='utf-8').read()
    base = open(os.path.join(os.path.dirname(fuente), '_base.css'), encoding='utf-8').read()
    propia = '\n'.join(re.findall(r'<style>(.*?)</style>', s, re.S))
    cuerpo = s[s.index('<body'):]
    cuerpo = re.sub(r'style="([^"]*)"', lambda m: 'style="%s"' % por_z(a_papel(m[1])), cuerpo)
    comun = open(os.path.join(AQUI, 'figuras-imprenta.css'), encoding='utf-8').read()
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><style>%s\n%s\n%s\n%s\n:root{--ancho:%dpx}</style></head>%s'
            % (*(por_z(x) for x in (a_papel(base), a_papel(propia), comun, open(hoja, encoding='utf-8').read())), ancho * Z, cuerpo))

REVISION = r"""(Z) => {
  const fig = document.querySelector('.figure'), F = fig.getBoundingClientRect(), R = {min: 99, cual: '', av: [], texto: []};
  const w = document.createTreeWalker(fig, NodeFilter.SHOW_TEXT), T = [];
  while (w.nextNode()) {
    const n = w.currentNode, p = n.parentElement, t = n.textContent.replace(/\s+/g, ' ').trim();
    if (!t || ['STYLE', 'SCRIPT', 'TITLE'].includes(p.tagName)) continue;
    const g = document.createRange(); g.selectNodeContents(n);
    const rs = [...g.getClientRects()].filter(r => r.width > .1);
    if (!rs.length) continue;
    R.texto.push(t);
    let pt = parseFloat(getComputedStyle(p).fontSize);
    if (p.ownerSVGElement) { const m = p.getScreenCTM(); pt *= Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)); }
    if (pt < R.min) { R.min = pt; R.cual = t; }
    for (const r of rs) {
      T.push({r, t, p});
      if (r.left < F.left - .6 * Z || r.right > F.right + .6 * Z || r.top < F.top - Z || r.bottom > F.bottom + Z) R.av.push('fuera de la figura: ' + t);
    }
    // el recuadro más cercano (fondo o filete) debe contener el texto
    for (let a = p; a && a !== fig; a = a.parentElement) {
      if (a.ownerSVGElement) break;
      const c = getComputedStyle(a);
      if (c.position === 'absolute' && c.backgroundColor === 'rgba(0, 0, 0, 0)') break;   // rótulo de eje, fuera de su caja a propósito
      if (c.backgroundColor !== 'rgba(0, 0, 0, 0)' || c.backgroundImage !== 'none' || parseFloat(c.borderLeftWidth) + parseFloat(c.borderRightWidth) > 0) {
        if (c.display === 'inline') break;
        const b = a.getBoundingClientRect();
        if (rs.some(r => r.left < b.left - .5 * Z || r.right > b.right + .5 * Z || r.top < b.top - 2 * Z || r.bottom > b.bottom + 2 * Z)) R.av.push('desborda su recuadro: ' + t);
        break;
      }
    }
  }
  for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) {
    const a = T[i], b = T[j]; if (a.t === b.t && a.p === b.p) continue;
    const x = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), y = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (x > Z && y > 3.2 * Z) R.av.push('encima: «' + a.t.slice(0, 40) + '» / «' + b.t.slice(0, 40) + '»');
  }
  R.av = [...new Set(R.av)]; R.alto = F.height / Z; R.ancho = F.width / Z; R.min /= Z; return R; }"""
VISIBLE = r"""() => { const R = [], w = document.createTreeWalker(document.querySelector('.figure'), NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const n = w.currentNode, g = document.createRange(); g.selectNodeContents(n);
    if (n.textContent.trim() && g.getClientRects().length && n.parentElement.tagName !== 'STYLE') R.push(n.textContent); } return R; }"""

def palabras(textos):
    return collections.Counter(' '.join(textos).split())

def main():
    libro, pedidas = sys.argv[1], sys.argv[2:]
    caja, d = LIBROS[libro]; d = os.path.join(SRC, d)
    hojas, fuentes, sale = (os.path.join(d, x) for x in ('figuras-fuente-imprenta', 'figuras-fuente', 'figuras-imprenta'))
    os.makedirs(sale, exist_ok=True)
    partes = collections.OrderedDict()
    for f in sorted(os.listdir(hojas)):
        n, ext = os.path.splitext(f)
        if ext in ('.css', '.html'):
            partes.setdefault(re.sub(r'-2$', '', n), []).append(f)
    mal = 0
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        for fig, archivos in partes.items():
            if pedidas and not any(fig.startswith(p) for p in pedidas): continue
            fuente, visto = os.path.join(fuentes, fig + '.html'), collections.Counter()
            for f in archivos:
                ruta, n = os.path.join(hojas, f), os.path.splitext(f)[0]
                m = re.match(r'(?:<!DOCTYPE html>)?\s*(?:/\*|<!--) *ancho: *(\d+)', open(ruta, encoding='utf-8').read(300))
                ancho = int(m[1]) if m else caja
                pag = nav.new_page(viewport={'width': ancho * Z, 'height': 700}, device_scale_factor=PPP / 72 / Z)
                if f.endswith('.css'): pag.set_content(componer(fuente, ruta, ancho))
                else: pag.set_content(propio(ruta))
                pag.evaluate('document.fonts.ready')
                r = pag.evaluate(REVISION, Z); visto += palabras(pag.evaluate(VISIBLE))
                tope = 268 if m else ALTO_MAX
                if r['min'] < MIN_PT: r['av'].append('rótulo de %.1f pt: %s' % (r['min'], r['cual']))
                if r['alto'] > tope: r['av'].append('alto %.0f > %d pt' % (r['alto'], tope))
                im = Image.open(io.BytesIO(pag.locator('.figure').screenshot())).convert('RGB')
                im.save(os.path.join(sale, n + '.png'), dpi=(PPP, PPP), optimize=True)
                print('%s %-32s %3.0f × %3.0f pt · rótulo menor %.1f pt' % ('✓' if not r['av'] else '✗', n, r['ancho'], r['alto'], r['min']))
                for a in r['av']: print('    ' + a)
                mal += bool(r['av']); pag.close()
            pag = nav.new_page(viewport={'width': 1600, 'height': 1000}); pag.goto('file://' + fuente)
            orig = palabras(pag.evaluate(VISIBLE)); pag.close()
            if orig != visto:
                mal += 1; print('    ✗ texto distinto del de pantalla · falta: %s · sobra: %s' % (dict(orig - visto), dict(visto - orig)))
        nav.close()
    sys.exit(1 if mal else 0)
main()

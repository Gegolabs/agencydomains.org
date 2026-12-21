#!/usr/bin/env python3
"""Pone la figura de La Montaña (a06) a página completa y apaisada en el PDF.

Uso: figura-apaisada.py <fuente.md> <directorio specs>

Reescribe en el Markdown del PDF la línea de la imagen a06 como una figura
girada que ocupa la página (paquete rotating, ver figura-apaisada.tex). A
ancho de caja sus rótulos quedan por debajo de 3 pt; así quedan sobre 4 pt.
La edición web no pasa por aquí: allí la imagen se amplía.
"""
import re, sys
src, specs = sys.argv[1], sys.argv[2].rstrip('/')
s = open(src, encoding='utf-8').read()
pat = re.compile(r'^!\[(?P<pie>[^\]]*)\]\((?P<ruta>figuras(?:-en)?/a06-montana\.png)\)\s*$', re.M)
def tex(t):
    for a, b in (('\\', r'\textbackslash{}'), ('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'), ('$', r'\$')):
        t = t.replace(a, b)
    return t
def fig(m):
    return ('```{=latex}\n\\begin{sidewaysfigure}[p]\\centering\n'
            '\\includegraphics[width=\\textheight,height=0.9\\textwidth,keepaspectratio]{%s/%s}\n'
            '\\caption{%s}\n\\end{sidewaysfigure}\n```' % (specs, m['ruta'], tex(m['pie'])))
s, n = pat.subn(fig, s)
if n != 1:
    sys.exit('figura-apaisada: esperaba una línea de imagen a06 y hallé %d' % n)
open(src, 'w', encoding='utf-8').write(s)

#!/usr/bin/env python3
"""La Montaña para imprenta (6×9), en dos partes: la ladera y cómo se lee.

    python3 a06-montana.py   →  a06-montana.html · a06-montana-2.html

Toma los textos y el paisaje del generador de pantalla
(../figuras-fuente/a06-montana.py), que no se modifica: usa su dibujo hasta los
senderos, lo estira en vertical y vuelve a colocar encima íconos y rótulos en
cuerpo legible. Los cortes de línea son lo único propio de este archivo; el
render comprueba que las palabras sean las mismas que en pantalla.
"""
import importlib.util, inspect, os
AQUI = os.path.dirname(os.path.abspath(__file__))
esp = importlib.util.spec_from_file_location('pantalla', os.path.join(AQUI, '..', 'figuras-fuente', 'a06-montana.py'))
P = importlib.util.module_from_spec(esp); esp.loader.exec_module(P)
CORTE = '    for p in (G_, F_, D_, C_, O_): refugio(*p)\n'
SY, ALTO = 1.35, 1535           # estirón vertical y alto de la escena
fuente = inspect.getsource(P.escena)
assert fuente.count(CORTE) == 1, 'cambió el generador de pantalla: revisar CORTE'

ROTULOS = '''
    base = o[:]; o.clear()
    def Y(y): return y * SY
    ini = next(i for i, x in enumerate(base) if x.startswith('<g clip-path'))
    paisaje = [x for x in base[ini + 1:] if not x.startswith('<circle cx="150" cy="135"')]   # el sol, sin estirar
    o.append(next(x for x in base if x.startswith('<circle cx="150" cy="135"')).replace('cy="135"', 'cy="125"'))
    def ico(x, y, k, f, *a):
        n = len(o); f(0, 0, *a); trozo = o[n:]; del o[n:]
        o.append('<g transform="translate(%.1f,%.1f) scale(%.2f)">%s</g>' % (x, y, k, ''.join(trozo)))
    def rot(x, y, lineas, size=23, fill=TI, weight=700, anchor='middle', **k): text(x, y, lineas, size, fill, weight, anchor, **k)
    for p in (G_, F_, D_, C_, O_): ico(p[0], Y(p[1]), 1.35, refugio)
    hx, hy, sx, sy = HC[0], Y(HC[1]), SM[0], Y(SM[1])
    o.append(f'<circle cx="{hx}" cy="{hy}" r="28" fill="#ffffff" stroke="{TI}" stroke-width="4"/><path d="M{hx-16},{hy+12} L{hx},{hy-16} L{hx+16},{hy+12} z" fill="#e3a81c" stroke="{TI}" stroke-width="2.5" stroke-linejoin="round"/>')
    o.append(f'<line x1="{sx}" y1="{sy+4}" x2="{sx}" y2="{sy-52}" stroke="{TI}" stroke-width="4" stroke-linecap="round"/><path d="M{sx},{sy-52} L{sx+38},{sy-38} L{sx},{sy-24} z" fill="#c4372c" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>')
    rot(1064, 58, [t['cumbre']], 21, weight=800, anchor='end'); rot(1064, 94, [t['cumbre_nom']], 35, weight=800, anchor='end'); rot(1064, 131, [t['cumbre_sub']], 23, weight=600, anchor='end')
    rot(735, 194, [t['tramo']], 21, weight=800); rot(735, 226, [t['tramo_nom']], 28, weight=800, italic=True)
    rot(300, 262, [t['alto']], 21, weight=800); rot(300, 297, [t['alto_nom']], 31, weight=800); rot(300, 332, [t['alto_sub']], 23, weight=600)
    o.append(f'<path d="M{hx-14},{hy-34} L{455},{350}" stroke="{TI}" stroke-width="2" fill="none"/>')
    def hito(x, y): o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{HALO}" stroke="{TI}" stroke-width="4.5"/><circle cx="{x}" cy="{y}" r="4" fill="{TI}"/>')
    hito(630, Y(273)); rot(652, 338, ['Aprobar solo', 'las excepciones'], anchor='start')
    hito(770, Y(371)); rot(752, Y(371) + 48, ['Reordenar', 'los cargos'])
    hito(860, Y(303)); rot(886, Y(303) + 62, ['Los agentes', 'deciden dentro', 'de sus', 'atribuciones,', 'las personas', 'auditan'], anchor='start')
    R = t['ref']
    rot(26, Y(650) - 58, [R['G']], 31, weight=800, anchor='start'); rot(300, 742, [R['F']], 31, weight=800, anchor='end')
    rot(545, 690, [R['D']], 31, weight=800, anchor='start'); rot(738, 736, [R['C']], 31, weight=800, anchor='start'); rot(896, Y(650), [R['O']], 31, weight=800, anchor='start')
    def esc(pts, s, lab, dx=27, dy=0, anc='start', cuerpo=22.5):
        x, y, _ = en(pts, s); y = Y(y)
        o.append(f'<path d="M0,-20 L19,14 L-19,14 z" fill="#ffd23f" stroke="{TI}" stroke-width="3" stroke-linejoin="round" transform="translate({x:.1f},{y:.1f})"/>')
        o.append(f'<text x="{x:.1f}" y="{y+4.5:.1f}" font-size="21" font-weight="800" fill="{TI}" text-anchor="middle" dominant-baseline="middle">!</text>')
        rot(x + dx, y + dy, lab, cuerpo, anchor=anc)
    for s, lab in ((.20, ['Delegar', 'desde el', 'primer día']), (.52, ['Permisos', 'de cada', 'alero'])): esc(AP[VE], s, lab)
    esc(GF[VE], .52, ['Miedo al', 'reemplazo'], 2, 50, 'middle')
    for s, lab in ((.15, ['Decidir qué', 'se sigue', 'comprando']), (.325, ['Especificar', 'en vez de', 'programar']), (.49, ['Confiar', 'en lo que', 'nadie leyó'])): esc(AP[NA], s, lab)
    esc(FD[NA], .5, ['Convivir', 'con el', 'sistema viejo'], 0, 62, 'middle'); esc(FD[VE], .5, t['esc_fd_ve'], 0, -38, 'middle')
    for s, lab in ((.15, ['Inversión', 'antes del', 'primer valor']), (.3, ['Fuentes', 'dispersas']), (.44, ['Un modelo', 'común', 'de datos'])): esc(AP[AZ], s, lab)
    for s, lab in ((.13, ['Mandato', 'del dueño']), (.295, ['Destino', 'de cada', 'gerente']), (.475, ['Registro de', 'compromisos']), (.74, ['Sombra:', 'la', 'compuerta'])): esc(AP[RO], s, lab)
    esc(AP[VI], .42, ['Consentimiento', 'para', 'observar'], 24, cuerpo=21.5)
    nombres = (['«Todo', 'se hace', 'a mano»'], ['«Nuestros', 'sistemas se', 'quedaron', 'atrás»'], ['«Decidimos', 'a ciegas»'], ['«Nos pesa la', 'burocracia»'], ['«Cada quien', 'a su', 'manera»'])
    for col, (_, pil, car), nom in zip((VE, NA, AZ, RO, VI), t['campos'], nombres):
        x, y = CAMP[col], Y(956); ico(x, y, 1.35, carpa, col); wb = len(pil) * 15.5 + 24
        o.append(f'<rect x="{x-wb/2:.1f}" y="{y+42:.1f}" width="{wb:.1f}" height="31" rx="15" fill="{col}" stroke="{HALO}" stroke-width="2"/>')
        rot(x, y + 59, [pil], 21, '#ffffff', 800, halo=False)
        for i, l in enumerate(nom): rot(x, y + 95 + i * 29, [l], 25, col, 800)
        rot(x, y + 95 + 4 * 29 + 4, [car], 23, weight=600, italic=True)
    rot(24, Y(956) - 4, [t['pilares']], 20.6, weight=800, anchor='start')
    W_ = 1064
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 1064 %d">' % (ALTO - 18), base[1].replace('</clipPath>', '</clipPath><clipPath id="marco"><rect x="18" y="18" width="1064" height="%d" rx="10"/></clipPath>' % (ALTO - 18))]
    svg += ['<g clip-path="url(#marco)"><g transform="scale(1,%s)">' % SY] + paisaje + ['</g>'] + o + ['</g>']
    svg.append('<rect x="20" y="20" width="1060" height="%d" rx="10" fill="none" stroke="%s" stroke-width="4"/></svg>' % (ALTO - 22, TI))
    return '\\n'.join(svg)
'''
amb = dict(vars(P), SY=SY, ALTO=ALTO)
exec(fuente[:fuente.index(CORTE)] + ROTULOS, amb)
t = P.T['es']
CAB = '''<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><style>
:root { --serif: "STIX Two Text", serif; --sans: "Liberation Sans", Arial, sans-serif; --bg: #faf7f2; }
* { box-sizing: border-box; } html, body { margin: 0; font: 7.2px/1.2 var(--sans); color: #2b2a26; }
.figure { width: 316px; background: #fff; } svg { display: block; }
%s</style></head><body><!-- generado por a06-montana.py; no se edita a mano -->
<div class="figure">%s</div></body></html>
'''
escena = amb['escena'](t)
open(os.path.join(AQUI, 'a06-montana.html'), 'w', encoding='utf-8').write(CAB % ('.figure > svg { width: 316px; font-family: var(--sans); }\n', escena))

# --- Segunda parte: cómo se lee ---------------------------------------------
AZ, VE, RO, VI, NA, TI = "#1d5fa8", "#1f7a44", "#c4372c", "#7b3aa6", "#d9730d", "#2b2a26"
R = t['ref']
def ic(d, w=14): return '<svg class="i" viewBox="-14 -12 28 24" style="width:%dpx;height:12px">%s</svg>' % (w, d)
b = f'stroke="{TI}" stroke-width="2" stroke-linejoin="round"'
IC = dict(
    s_base=ic(f'<path d="M-12,10 0,-10 12,10z" fill="{RO}" {b}/>'), s_esc=ic(f'<path d="M0,-10 10,8 -10,8z" fill="#ffd23f" {b}/>'),
    s_ref=ic(f'<path d="M-12,0 0,-11 12,0z" fill="{TI}"/><rect x="-8" y="0" width="16" height="10" fill="#fff" {b}/>'), s_alto=ic(f'<path d="M-10,9 0,-9 10,9z" fill="#e3a81c" {b}/>'),
    s_cumbre=ic(f'<path d="M-6,10V-11" {b}/><path d="M-6,-11 12,-5 -6,1z" fill="{RO}" {b}/>'), s_hito=ic(f'<circle r="7" fill="#fffdf5" stroke="{TI}" stroke-width="3"/><circle r="2.3" fill="{TI}"/>'),
    s_cf='<svg class="i" viewBox="0 0 62 14" style="width:44px;height:10px"><path d="M7,7H55" stroke="#8a6d3b" stroke-width="13" stroke-linecap="round"/><path d="M7,7H55" stroke="#f0e2b6" stroke-width="9" stroke-linecap="round"/>%s</svg>'
         % ''.join('<rect x="%d" y="1" width="8" height="12" rx="2" fill="%s" stroke="#fffdf5" stroke-width="1.4"/>' % (10 + i * 11, c) for i, c in enumerate((RO, VI, AZ, NA))))
h = f'<h2>{" ".join(t["titulo"])}</h2><p class="st">{t["subtitulo"]}</p><h3>{t["h_senderos"]}</h3>'
for (col, ruta, n), nom in zip([(VE, "GFDCO", 4), (NA, "FDCOG", 4), (AZ, "DCOGF", 3), (RO, "COGFD", 4), (VI, "OGFDC", 1)], t['lin']):
    h += f'<div class="s"><i style="background:{col}"></i><b>{nom}</b><span>{t["nesc"](n)}</span><p>{" → ".join(R[k] for k in ruta)}</p></div>'
h += f'<h3>{t["h_refugios"]}</h3><div class="r">' + ''.join(f'<b>{R[k]}</b><p>{d}</p>' for k, d in zip("GFDCO", t['refdes'])) + '</div>'
h += f'<h3>{t["h_senales"]}</h3><div class="g">' + ''.join(f'<div>{IC[k]}<p>{t[k]}</p></div>' for k in ('s_base', 's_esc', 's_alto', 's_ref', 's_hito', 's_cumbre', 's_cf')) + '</div>'
h += f'<h3>{t["h_sube"]}</h3><div class="n">' + ''.join(f'<b>{i}</b><p>{x}</p>' for i, x in enumerate(t['reglas'], 1)) + '</div>'
h += f'<div class="e"><b>{t["equipo"]}</b><p>{t["equipo1"]}</p><p>{t["equipo2"]}</p></div>'
open(os.path.join(AQUI, 'a06-montana-2.html'), 'w', encoding='utf-8').write(CAB % ('''
h2 { font: 700 11.5px/1.15 var(--serif); margin: 0; } p { margin: 0; } .st { font: italic 8.4px/1.3 var(--serif); }
h3 { font-size: 7.4px; margin: 5px 0 2.5px; border-bottom: .8px solid; padding-bottom: 1px; }
.s { display: grid; grid-template-columns: 17px 1fr auto; gap: 0 6px; margin-bottom: 1.5px; line-height: 1.15; } .s i { height: 2.4px; border-radius: 2px; margin-top: 3.6px; } .s b { font-size: 7.8px; } .s span { font-size: 7px; } .s p { grid-column: 2 / 4; font-size: 7.2px; }
.r { display: grid; grid-template-columns: 56px 1fr; gap: 1.5px 6px; line-height: 1.2; }
.g { display: grid; grid-template-columns: 1.15fr 1fr .9fr; gap: 1.5px 3px; } .g div { display: flex; align-items: center; gap: 3px; } .g div:last-child { grid-column: 1 / -1; } .i { flex-shrink: 0; }
.n { display: grid; grid-template-columns: 10px 1fr; gap: 2px 6px; line-height: 1.17; } .n b { background: #2b2a26; color: #fff; border-radius: 50%; width: 10px; height: 10px; font-size: 7px; line-height: 10px; text-align: center; }
.e { border: .8px solid #2b2a26; border-radius: 5px; background: #fffdf5; padding: 4px 7px; margin-top: 5px; line-height: 1.17; }
''', h))

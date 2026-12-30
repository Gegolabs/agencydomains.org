#!/usr/bin/env python3
"""Figura a06 · La Montaña — generador.

Escribe la fuente HTML de la figura, con el SVG en línea dentro del marco
.figure de _base.css, en el idioma pedido:

    python3 a06-montana.py --lang es   →  figuras-fuente/a06-montana.html
    python3 a06-montana.py --lang en   →  figuras-fuente-en/a06-montana.html
    python3 a06-montana.py             →  las dos

El HTML se renderiza a PNG como las demás figuras (render.sh), sobre el lienzo
de la casa de 1600 × 1000. La escena se dibuja en 1600 × 1200 y se inscribe en
ese lienzo; conserva su paleta propia, y el fondo y las tipografías son las de
_base.css.
"""
import argparse, math, os, random, textwrap

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = {'es': os.path.join(AQUI, 'a06-montana.html'),
          'en': os.path.join(AQUI, '..', 'figuras-fuente-en', 'a06-montana.html')}

T = {
 'es': dict(
  cumbre='CUMBRE', cumbre_nom='Organización en tiempo real', cumbre_sub='las personas fijan hasta dónde; los agentes deciden y operan',
  tramo='ÚLTIMO TRAMO', tramo_nom='Autoridad delegada',
  alto='CAMPAMENTO ALTO', alto_nom='Gemelo digital de la operación', alto_sub='aquí todo se ve en vivo',
  hito1=['Aprobar solo', 'las excepciones'], hito2=['Reordenar', 'los cargos'], hito3=['Los agentes deciden', 'dentro de sus atribuciones,', 'las personas auditan'],
  ref=dict(G='Delegación', F='Fábrica', D='Conocimiento', C='Coordinación', O='Mirador'),
  esc_ve=[['Delegar desde', 'el primer día'], ['Permisos de', 'cada alero']], esc_gf=['Miedo al', 'reemplazo'],
  esc_na=[['Decidir qué se', 'sigue comprando'], ['Especificar en vez', 'de programar'], ['Confiar en lo que', 'nadie leyó']],
  esc_fd_na=['Convivir con el', 'sistema viejo'], esc_fd_ve=['Datos sucios'],
  esc_az=[['Inversión antes', 'del primer valor'], ['Fuentes', 'dispersas'], ['Un modelo', 'común de datos']],
  esc_ro=[['Mandato', 'del dueño'], ['Destino de', 'cada gerente'], ['Registro de', 'compromisos'], ['Sombra:', 'la compuerta']],
  esc_vi=['Consentimiento', 'para observar'],
  campos=[(['«Todo se', 'hace a mano»'], 'PERSONAS', 'la rápida'), (['«Nuestros sistemas', 'se quedaron atrás»'], 'SISTEMAS', 'la ambiciosa'),
          (['«Decidimos', 'a ciegas»'], 'DATOS', 'la prudente'), (['«Nos pesa', 'la burocracia»'], 'GOBIERNO', 'la radical'),
          (['«Cada quien', 'a su manera»'], 'PROCESOS', 'la discreta')],
  pilares='PILARES',
  equipo='El equipo de la subida: el taller',
  equipo1='Todos los senderos salen con el mismo equipo: una fábrica básica, con las luces encendidas, que construye lo que cada refugio necesita.',
  equipo2='Sale también con la Trust Infrastructure: protección de los datos sensibles y rastro de todo lo que un agente hace.',
  titulo=['El camino agentivo a la', 'organización en tiempo real'], subtitulo='Cinco refugios, cinco senderos y una cumbre',
  h_senderos='SENDEROS', h_refugios='REFUGIOS', h_senales='SEÑALES', h_sube='¿CÓMO SE SUBE?',
  lin=['«Todo se hace a mano»', '«Nuestros sistemas se quedaron atrás»', '«Decidimos a ciegas»', '«Nos pesa la burocracia»', '«Cada quien a su manera»'],
  nesc=lambda n: f'{n} escollo' + ('' if n == 1 else 's'),
  refdes=['cada persona delega en su alero, el agente que trabaja con ella',
          'los agentes forjan, sin personas en la línea, las piezas con que trabajan; vista desde la organización, una fábrica de software propia (Software Dark Factory)',
          'la organización pregunta y un agente responde, sobre datos reunidos y en un mismo idioma',
          'quién decide qué, y los compromisos',
          'los agentes miran cómo se trabaja, sin intervenir'],
  s_base='Campamento base: un dolor', s_esc='Escollo: un tramo difícil', s_ref='Refugio: estación común', s_alto='Campamento alto',
  s_cumbre='Cumbre: fin de todos', s_hito='Hito del tramo final', s_cf='Cortafuegos: cinturón compartido; las marcas dicen quién pasa',
  reglas=['Cada campamento base lleva el nombre de un dolor. Sales del tuyo. Si falta dinero, del más barato: su éxito paga el siguiente.',
          'Todos salen con el mismo equipo: el taller, una fábrica básica con las luces encendidas. Lo cargas tú o lo llevan sherpas.',
          'Los triángulos son los escollos propios de cada sendero: los de entrar por ahí y los de su orden. No pesan todos lo mismo. Lo que cuesta cada refugio lo pagan todos.',
          'Los refugios son los mismos para todos y cada color va por su propio sendero. Del Mirador a Delegación se baja al cortafuegos y se sigue por él.',
          'En cada refugio te quedas lo que necesites; en el primero, a fondo. Subes por rebanadas: un proceso de punta a punta antes de abrir el siguiente.',
          'Todos pasan por los cinco refugios y se juntan en el campamento alto, el gemelo digital de la operación. Desde ahí las personas delegan en los agentes, decisión por decisión, hasta la cumbre.'],
  html_titulo='La Montaña — cinco refugios, cinco senderos y una cumbre',
 ),
 'en': dict(
  cumbre='SUMMIT', cumbre_nom='Real-time organization', cumbre_sub='people set how far; agents decide and operate',
  tramo='LAST STRETCH', tramo_nom='Delegated authority',
  alto='HIGH CAMP', alto_nom='Digital twin of the operation', alto_sub='here everything is seen live',
  hito1=['Approve only', 'the exceptions'], hito2=['Reorder', 'the posts'], hito3=['Agents decide', 'within their remit,', 'people audit'],
  ref=dict(G='Delegation', F='Factory', D='Knowledge', C='Coordination', O='Lookout'),
  esc_ve=[['Delegating from', 'day one'], ['Each wingman’s', 'permissions']], esc_gf=['Fear of', 'replacement'],
  esc_na=[['Deciding what is', 'still bought'], ['Specifying instead', 'of programming'], ['Trusting what', 'no one read']],
  esc_fd_na=['Living with the', 'old system'], esc_fd_ve=['Dirty data'],
  esc_az=[['Investment before', 'the first value'], ['Scattered', 'sources'], ['A common', 'data model']],
  esc_ro=[['The owner’s', 'mandate'], ['Each manager’s', 'destination'], ['Register of', 'commitments'], ['Shadow:', 'the gate']],
  esc_vi=['Consent', 'to observe'],
  campos=[(['“Everything is', 'done by hand”'], 'PEOPLE', 'the fast one'), (['“Our systems', 'fell behind”'], 'SYSTEMS', 'the ambitious one'),
          (['“We decide', 'blind”'], 'DATA', 'the prudent one'), (['“Bureaucracy', 'weighs on us”'], 'GOVERNANCE', 'the radical one'),
          (['“Everyone', 'their own way”'], 'PROCESSES', 'the discreet one')],
  pilares='PILLARS',
  equipo='The gear for the climb: the workshop',
  equipo1='Every trail sets out with the same gear: a basic factory, with the lights on, that builds what each refuge needs.',
  equipo2='It also carries the Trust Infrastructure: protection of sensitive data and a trace of everything an agent does.',
  titulo=['The agentive path to the', 'real-time organization'], subtitulo='Five refuges, five trails, and one summit',
  h_senderos='TRAILS', h_refugios='REFUGES', h_senales='SIGNS', h_sube='HOW DO YOU CLIMB?',
  lin=['“Everything is done by hand”', '“Our systems fell behind”', '“We decide blind”', '“Bureaucracy weighs on us”', '“Everyone their own way”'],
  nesc=lambda n: f'{n} hazard' + ('' if n == 1 else 's'),
  refdes=['each person delegates to their wingman, the agent that works with them',
          'agents forge, with no people on the line, the pieces they work with; seen from the organization, a software factory of its own (Software Dark Factory)',
          'the organization asks and an agent answers, on data brought together and in one language',
          'who decides what, and the commitments',
          'agents watch how work is done, without intervening'],
  s_base='Base camp: a pain', s_esc='Hazard: a difficult stretch', s_ref='Refuge: a shared station', s_alto='High camp',
  s_cumbre='Summit: where all end', s_hito='Milestone of the last stretch', s_cf='Firebreak: a shared belt; the marks say who passes',
  reglas=['Each base camp bears the name of a pain. You set out from yours. If money is short, from the cheapest: its success pays for the next.',
          'All set out with the same gear: the workshop, a basic factory with the lights on. You carry it or sherpas do.',
          'The triangles are each trail’s own hazards: those of entering there and those of its order. They do not all weigh the same. What each refuge costs, all pay.',
          'The refuges are the same for all, and each color goes by its own trail. From the Lookout to Delegation you drop to the firebreak and follow it.',
          'At each refuge you stay as long as you need; at the first, in depth. You climb in slices: one process end to end before opening the next.',
          'All pass through the five refuges and meet at the high camp, the digital twin of the operation. From there people delegate to agents, decision by decision, up to the summit.'],
  html_titulo='The Mountain — five refuges, five trails, and one summit',
 ),
}


def escena(t):
    W, H = 1600, 1200; B = H - 18
    AZ, VE, RO, VI, NA, TI, GR = "#1d5fa8", "#1f7a44", "#c4372c", "#7b3aa6", "#d9730d", "#2b2a26", "#5f5a4e"
    HALO = "#fffdf5"
    o = []

    def text(x, y, lines, size=15, fill=TI, weight=400, anchor="middle", halo=True, italic=False, serif=False):
        lh = size * 1.22; y0 = y - (len(lines) - 1) * lh / 2
        h = f' paint-order="stroke" stroke="{HALO}" stroke-width="{max(3.4, size*0.34):.1f}" stroke-linejoin="round"' if halo else ''
        it = ' font-style="italic"' if italic else ''
        ff = ' style="font-family: var(--serif)"' if serif else ''
        for i, l in enumerate(lines):
            o.append(f'<text x="{x:.1f}" y="{y0+i*lh:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" dominant-baseline="middle"{h}{it}{ff}>{l}</text>')

    def sendero(d, color, w=5):
        o.append(f'<path d="{d}" fill="none" stroke="{HALO}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

    def bez(p0, p1, p2, s): return ((1-s)**2*p0[0]+2*(1-s)*s*p1[0]+s*s*p2[0], (1-s)**2*p0[1]+2*(1-s)*s*p1[1]+s*s*p2[1])

    def escollo(x, y, lab, dx, dy, anc):
        o.append(f'<path d="M0,-13 L12,9 L-12,9 z" fill="#ffd23f" stroke="{TI}" stroke-width="2.2" stroke-linejoin="round" transform="translate({x:.1f},{y:.1f})"/>')
        o.append(f'<text x="{x:.1f}" y="{y+3:.1f}" font-size="12" font-weight="800" fill="{TI}" text-anchor="middle" dominant-baseline="middle">!</text>')
        text(x+dx, y+dy, lab, 11.5, TI, 700, anc)

    def carpa(x, y, color):
        o.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#ffffff" stroke="{TI}" stroke-width="3"/>')
        o.append(f'<path d="M{x-15},{y+11} L{x},{y-14} L{x+15},{y+11} z" fill="{color}" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>')
        o.append(f'<path d="M{x-4},{y+11} L{x},{y+1} L{x+4},{y+11} z" fill="#ffffff"/>')

    def refugio(x, y):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25" fill="#ffffff" stroke="{TI}" stroke-width="3.5"/>')
        o.append(f'<path d="M{x-14:.1f},{y-1:.1f} L{x:.1f},{y-14:.1f} L{x+14:.1f},{y-1:.1f} z" fill="{TI}"/>')
        o.append(f'<rect x="{x-10:.1f}" y="{y-1:.1f}" width="20" height="13" fill="#ffffff" stroke="{TI}" stroke-width="2.2"/>')
        o.append(f'<rect x="{x-3:.1f}" y="{y+4:.1f}" width="6" height="8" fill="{TI}"/>')

    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" style="font-family: var(--sans)">')
    o.append(f'<defs><clipPath id="esc"><rect x="18" y="18" width="1064" height="{H-36}" rx="10"/></clipPath>'
             '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f86c4"/><stop offset="0.28" stop-color="#9fd0ea"/><stop offset="0.46" stop-color="#dff0f5"/></linearGradient>'
             '<linearGradient id="roca" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86b08a"/><stop offset="0.5" stop-color="#9cc29a"/><stop offset="1" stop-color="#b5d1a6"/></linearGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" style="fill: var(--bg)"/>')
    o.append('<g clip-path="url(#esc)">')
    o.append(f'<rect x="18" y="18" width="1064" height="{H-36}" fill="url(#cielo)"/>')
    o.append('<circle cx="150" cy="135" r="44" fill="#fff3c9" opacity="0.95"/><circle cx="150" cy="135" r="70" fill="#fff3c9" opacity="0.25"/>')

    def nube(x, y, s=1.0, op=0.9):
        for dx, dy, rx, ry in [(0, 0, 62, 20), (-38, 8, 40, 15), (42, 7, 46, 16), (8, -13, 36, 16)]:
            o.append(f'<ellipse cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" rx="{rx*s:.0f}" ry="{ry*s:.0f}" fill="#ffffff" opacity="{op}"/>')
    nube(500, 135, 0.9); nube(690, 100, 0.8, 0.8)
    for gx, gy in [(300, 112), (334, 96), (366, 120)]:
        o.append(f'<path d="M{gx-13},{gy-5} Q{gx-5},{gy-11} {gx},{gy} Q{gx+5},{gy-11} {gx+13},{gy-5}" fill="none" stroke="#1d5fa8" stroke-width="3.2" stroke-linecap="round"/><circle cx="{gx}" cy="{gy+1}" r="2.6" fill="#f2b90f"/>')
    FILA = [(18, 430), (90, 400), (190, 365), (250, 395), (310, 430), (380, 370), (470, 300), (510, 325), (545, 345), (585, 310), (630, 270), (690, 320), (740, 360), (800, 378), (860, 300), (930, 215), (990, 265), (1040, 300), (1082, 325)]
    pf = " ".join(f"{x},{y}" for x, y in FILA)
    o.append(f'<rect x="183" y="322" width="14" height="48" rx="3" fill="#f3efe6" stroke="{TI}" stroke-width="2"/><rect x="170" y="358" width="40" height="10" fill="#f3efe6" stroke="{TI}" stroke-width="2"/>')
    o.append(f'<polygon points="{pf} 1082,{B} 18,{B}" fill="url(#roca)" stroke="#3f6b4a" stroke-width="2.5" stroke-linejoin="round"/>')
    o.append(f'<polygon points="630,270 690,320 740,360 800,378 860,300 930,215 990,265 1040,300 1082,325 1082,{B} 640,{B} 600,760 640,470" fill="#1f4a33" opacity="0.13"/>')
    for d in ["M190,365 L205,450 L180,540 L200,640 L185,760", "M380,370 L365,450 L390,540 L370,650 L385,780", "M470,300 L490,400 L465,500 L485,620", "M630,270 L615,380 L640,480 L620,600 L635,740", "M800,378 L815,470 L795,560 L812,680", "M930,215 L915,330 L940,430 L920,540", "M310,430 L300,520 L318,610", "M1040,300 L1030,400 L1048,500", "M90,400 L100,480 L85,560"]:
        o.append(f'<path d="{d}" fill="none" stroke="#2f5d44" stroke-width="1.8" opacity="0.38" stroke-linejoin="round"/>')
    o.append(f'<path d="M18,800 Q300,762 550,806 T1082,786 L1082,{B} L18,{B} z" fill="#b7cfa2" opacity="0.75"/>')
    # la ciudad al pie
    o.append(f'<rect x="18" y="905" width="1064" height="{B-905}" fill="#ece5d2"/>')
    random.seed(7); x = 18
    while x < 1082:
        w = random.choice([18, 22, 26, 30, 34]); hh = random.choice([22, 30, 38, 46, 58, 70]); col = random.choice(["#d9d2c2", "#cfc7b6", "#e0d3bf", "#d6c4b0", "#c9cfd0"])
        o.append(f'<rect x="{x}" y="{905-hh}" width="{w}" height="{hh+6}" fill="{col}" stroke="#a99f8a" stroke-width="1"/>')
        for wy in range(905-hh+6, 905, 10): o.append(f'<line x1="{x+4}" y1="{wy}" x2="{x+w-4}" y2="{wy}" stroke="#a99f8a" stroke-width="1" opacity="0.6"/>')
        x += w + random.choice([2, 4, 8])
    for tx_ in (626, 655):
        o.append(f'<rect x="{tx_}" y="778" width="22" height="133" fill="#d3d8d9" stroke="#8f9aa0" stroke-width="1.2"/>')
        for wy in range(786, 905, 9): o.append(f'<line x1="{tx_+3}" y1="{wy}" x2="{tx_+19}" y2="{wy}" stroke="#8f9aa0" stroke-width="1" opacity="0.6"/>')

    # refugios, de izquierda a derecha: Delegación, Fábrica, Conocimiento, Coordinación, Mirador
    G_, F_, D_, C_, O_ = (150, 650), (330, 592), (510, 562), (690, 577), (850, 650)
    HC = (545, 345); SM = (930, 215)
    random.seed(11)

    def qp(p0, p1, p2, n=90): return [bez(p0, p1, p2, i/n) for i in range(n+1)]

    def organico(pts, A=4):
        L = [0]
        for i in range(1, len(pts)): L.append(L[-1]+math.hypot(pts[i][0]-pts[i-1][0], pts[i][1]-pts[i-1][1]))
        f1, f2, f3 = random.uniform(0, 6.28), random.uniform(0, 6.28), random.uniform(0, 6.28); k = L[-1]/100
        out = []
        for i, (x, y) in enumerate(pts):
            s = L[i]/L[-1]; a_ = pts[max(i-1, 0)]; b_ = pts[min(i+1, len(pts)-1)]
            dx, dy = b_[0]-a_[0], b_[1]-a_[1]; m = math.hypot(dx, dy) or 1
            v = min(1.0, s/0.14, (1-s)/0.14)
            off = A*v*(0.55*math.sin(6.28*0.55*k*s+f1)+0.30*math.sin(6.28*1.3*k*s+f2)+0.15*math.sin(6.28*2.6*k*s+f3))
            out.append((x-dy/m*off, y+dx/m*off))
        return out

    def dp(pts): return "M "+" L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

    def en(pts, s):
        i = min(len(pts)-2, max(1, int(s*(len(pts)-1)))); x, y = pts[i]
        return x, y, math.degrees(math.atan2(pts[i+1][1]-pts[i-1][1], pts[i+1][0]-pts[i-1][0]))

    def tramo(p0, c, p2, col, A=4): pts = organico(qp(p0, c, p2), A); sendero(dp(pts), col); return pts

    # el cortafuegos: un cinturón que cruza toda la ladera; del Mirador a Delegación se va por él
    def cfy(x): return 746+8*math.sin(x/95+0.7)+5*math.sin(x/38+2.0)
    CF = [(x, cfy(x)) for x in range(10, 1092, 6)]

    def franja(d, w):
        o.append(f'<path d="{d}" fill="none" stroke="#8a6d3b" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<path d="{d}" fill="none" stroke="#f0e2b6" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    BO = (796, cfy(796)); BG = (206, cfy(206))
    RAM_O = qp(O_, (842, 722), BO, 40); RAM_G = qp(G_, (158, 722), BG, 40)[::-1]
    CF_MED = [p for p in CF if BG[0]-6 <= p[0] <= BO[0]+6]
    o.append(f'<path d="{dp(CF)}" fill="none" stroke="#a08a58" stroke-width="19" opacity="0.75"/><path d="{dp(CF)}" fill="none" stroke="#e6dcb4" stroke-width="15"/>')
    rm = random.Random(5)

    def maleza(x):
        y = cfy(x)+rm.uniform(-6, 6); c = rm.choice(["#4f8a4f", "#5f9a58", "#3f7a46"])
        if rm.random() < 0.35: o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rm.uniform(4,7):.1f}" ry="{rm.uniform(2.5,4):.1f}" fill="{c}" opacity="0.8"/>')
        else:
            h = rm.uniform(6, 10)
            o.append(f'<path d="M{x-3.5:.1f},{y+3:.1f} l-2,{-h*0.8:.1f} M{x:.1f},{y+3:.1f} l0,{-h:.1f} M{x+3.5:.1f},{y+3:.1f} l2.5,{-h*0.8:.1f}" fill="none" stroke="{c}" stroke-width="1.9" stroke-linecap="round"/>')
    x = 24
    while x < 1082:
        if x < BG[0]-16 or x > BO[0]+16: maleza(x)
        x += rm.uniform(13, 24)
    franja(dp(RAM_O), 16); franja(dp(RAM_G), 16)
    dm = dp(CF_MED)
    o.append(f'<path d="{dm}" fill="none" stroke="#8a6d3b" stroke-width="21" stroke-linejoin="round"/><path d="{dm}" fill="none" stroke="#f0e2b6" stroke-width="17" stroke-linejoin="round"/>')
    o.append(f'<path d="{dm}" fill="none" stroke="#8a6d3b" stroke-width="1.4" stroke-dasharray="7 7" opacity="0.8"/>')

    # entre refugios, cada color por su propio sendero (carriles de arriba hacia abajo)
    def carriles(p0, p2, cx_, ys, cols):
        return {col: tramo(p0, (cx_, cy_), p2, col) for cy_, col in zip(ys, cols)}
    GF = carriles(G_, F_, 240, (536, 578, 622, 668), (AZ, RO, VI, VE))
    FD = carriles(F_, D_, 420, (498, 540, 583, 628), (VE, RO, VI, NA))
    DC = carriles(D_, C_, 600, (492, 536, 581, 627), (VI, VE, AZ, NA))
    CO = carriles(C_, O_, 775, (548, 590, 632, 674), (VE, RO, AZ, NA))
    # subidas al campamento alto, cada una por su ladera
    tramo(G_, (200, 470), (HC[0]-15, HC[1]+1), NA, 6)
    tramo(F_, (385, 445), (HC[0]-10, HC[1]+9), AZ, 5)
    tramo(D_, (500, 455), (HC[0]-2, HC[1]+13), RO, 4)
    tramo(C_, (640, 470), (HC[0]+5, HC[1]+12), VI, 5)
    tramo(O_, (790, 440), (HC[0]+13, HC[1]+6), VE, 5)
    # aproximaciones desde los campamentos base
    CAMP = {VE: 150, NA: 330, AZ: 510, RO: 690, VI: 870}
    ap = {VE: ((150, 960), (120, 800), G_), NA: ((330, 960), (352, 780), F_), AZ: ((510, 960), (488, 780), D_), RO: ((690, 960), (712, 780), C_), VI: ((870, 960), (884, 820), O_)}
    AP = {col: tramo(p0, p1, p2, col, 6) for col, (p0, p1, p2) in ap.items()}
    CUATRO = (RO, VI, AZ, NA)

    def grupo(x, y, ang):
        o.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">')
        for i, col in enumerate(CUATRO): o.append(f'<rect x="{-30+i*13}" y="-6.5" width="10" height="13" rx="2.5" fill="{col}" stroke="{HALO}" stroke-width="1.8"/>')
        o.append(f'<path d="M25,-6 L34,0 L25,6 z" fill="{TI}" stroke="{HALO}" stroke-width="1.5" stroke-linejoin="round"/></g>')
    for xm in (610, 420): grupo(xm, cfy(xm), 180+math.degrees(math.atan2(cfy(xm+3)-cfy(xm-3), 6)))
    grupo(*en(RAM_O, 0.55)); grupo(*en(RAM_G, 0.45))
    ar = "M 545,345 L 585,312 L 630,273 L 690,322 L 740,362 L 800,380 L 860,303 L 930,219"
    o.append(f'<path d="{ar}" fill="none" stroke="{HALO}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><path d="{ar}" fill="none" stroke="{TI}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 9"/>')
    for p in (G_, F_, D_, C_, O_): refugio(*p)
    o.append(f'<circle cx="{HC[0]}" cy="{HC[1]}" r="21" fill="#ffffff" stroke="{TI}" stroke-width="3.5"/>')
    o.append(f'<path d="M{HC[0]-12},{HC[1]+9} L{HC[0]},{HC[1]-12} L{HC[0]+12},{HC[1]+9} z" fill="#e3a81c" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<line x1="{SM[0]}" y1="{SM[1]+4}" x2="{SM[0]}" y2="{SM[1]-38}" stroke="{TI}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(f'<path d="M{SM[0]},{SM[1]-38} L{SM[0]+28},{SM[1]-28} L{SM[0]},{SM[1]-18} z" fill="#c4372c" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>')
    # rótulos de la montaña
    text(1070, 106, [t['cumbre']], 11, GR, 800, "end"); text(1070, 128, [t['cumbre_nom']], 17, TI, 800, "end"); text(1070, 149, [t['cumbre_sub']], 11, GR, 600, "end")
    text(792, 190, [t['tramo']], 10.5, GR, 800); text(792, 207, [t['tramo_nom']], 13.5, TI, 800, italic=True)
    text(455, 212, [t['alto']], 11, GR, 800); text(455, 233, [t['alto_nom']], 15.5, TI, 800); text(455, 253, [t['alto_sub']], 10.8, GR, 600)
    o.append(f'<path d="M{HC[0]-6},{HC[1]-24} L{500},{263}" stroke="{TI}" stroke-width="1.2" fill="none"/>')

    def hito(x, y): o.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{HALO}" stroke="{TI}" stroke-width="3.5"/><circle cx="{x}" cy="{y}" r="2.6" fill="{TI}"/>')
    hito(630, 273); text(646, 250, t['hito1'], 12, TI, 700, "start")
    hito(770, 371); text(770, 407, t['hito2'], 12, TI, 700)
    hito(860, 303); text(884, 300, t['hito3'], 12, TI, 700, "start")
    R = t['ref']
    text(116, 640, [R['G']], 15.5, TI, 800, "end")
    text(306, 546, [R['F']], 15.5, TI, 800, "end")
    text(538, 516, [R['D']], 15.5, TI, 800, "start")
    text(718, 538, [R['C']], 15.5, TI, 800, "start")
    text(884, 650, [R['O']], 15.5, TI, 800, "start")

    # escollos
    def esc(pts, s, lab, dx=22, dy=0, anc="start"): x, y, _ = en(pts, s); escollo(x, y, lab, dx, dy, anc)
    for s, lab in zip((0.20, 0.50), t['esc_ve']): esc(AP[VE], s, lab)
    esc(GF[VE], 0.50, t['esc_gf'], 4, 34, "middle")
    for s, lab in zip((0.12, 0.28, 0.44), t['esc_na']): esc(AP[NA], s, lab)
    esc(FD[NA], 0.50, t['esc_fd_na'], 0, 34, "middle")
    esc(FD[VE], 0.50, t['esc_fd_ve'], -2, -24, "middle")
    for s, lab in zip((0.13, 0.30, 0.46), t['esc_az']): esc(AP[AZ], s, lab)
    for s, lab in zip((0.10, 0.27, 0.43, 0.74), t['esc_ro']): esc(AP[RO], s, lab)
    esc(AP[VI], 0.5, t['esc_vi'])
    # campamentos base
    for col, (nom, pil, car) in zip((VE, NA, AZ, RO, VI), t['campos']):
        x = CAMP[col]; carpa(x, 956, col); wb = len(pil)*7.4+24
        o.append(f'<rect x="{x-wb/2:.1f}" y="988" width="{wb:.1f}" height="18" rx="9" fill="{col}" stroke="{HALO}" stroke-width="1.6"/>')
        text(x, 997.5, [pil], 10.6, "#ffffff", 800, halo=False)
        text(x, 1026, nom, 15.5, col, 800); text(x, 1055, [car], 11, GR, 600, italic=True)
    text(98, 997.5, [t['pilares']], 10.2, GR, 800, "end")
    # el equipo de la subida
    o.append(f'<rect x="36" y="1086" width="1028" height="78" rx="12" fill="{HALO}" stroke="{TI}" stroke-width="2"/>')
    mx, my = 80, 1125
    o.append(f'<path d="M{mx-10},{my-18} q10,-12 20,0" fill="none" stroke="{TI}" stroke-width="3"/><rect x="{mx-17}" y="{my-18}" width="34" height="40" rx="9" fill="#b9814a" stroke="{TI}" stroke-width="2.5"/><rect x="{mx-11}" y="{my}" width="22" height="14" rx="3" fill="#e3b37a" stroke="{TI}" stroke-width="2"/><line x1="{mx-17}" y1="{my-6}" x2="{mx+17}" y2="{my-6}" stroke="{TI}" stroke-width="2"/>')
    text(116, 1110, [t['equipo']], 14.5, TI, 800, "start", halo=False)
    text(116, 1132, [t['equipo1']], 11.6, TI, 500, "start", halo=False)
    text(116, 1149, [t['equipo2']], 11.6, TI, 500, "start", halo=False)
    o.append('</g>')
    o.append(f'<rect x="18" y="18" width="1064" height="{H-36}" rx="10" fill="none" stroke="{TI}" stroke-width="3"/>')

    # panel
    px, pw = 1112, 458
    text(px, 58, t['titulo'], 27, TI, 800, "start", halo=False, serif=True)
    text(px, 124, [t['subtitulo']], 15.5, GR, 400, "start", halo=False, italic=True, serif=True)

    def titulo(y, s): o.append(f'<line x1="{px}" y1="{y+12}" x2="{px+pw}" y2="{y+12}" stroke="{TI}" stroke-width="2"/>'); text(px, y-4, [s], 14.5, TI, 800, "start", halo=False)
    titulo(168, t['h_senderos'])
    NOM = {"C": R['C'], "O": R['O'], "G": R['G'], "D": R['D'], "F": R['F']}
    lin = [(VE, "GFDCO", 4), (NA, "FDCOG", 4), (AZ, "DCOGF", 3), (RO, "COGFD", 4), (VI, "OGFDC", 1)]
    y = 206
    for (col, ruta, ne), n in zip(lin, t['lin']):
        o.append(f'<line x1="{px}" y1="{y}" x2="{px+34}" y2="{y}" stroke="{col}" stroke-width="5.5" stroke-linecap="round"/>')
        text(px+46, y, [n], 13.8, TI, 800, "start", halo=False); text(px+pw, y, [t['nesc'](ne)], 11, GR, 500, "end", halo=False)
        text(px+46, y+18, [" → ".join(NOM[k] for k in ruta)], 11.5, TI, 500, "start", halo=False)
        y += 46
    titulo(y+6, t['h_refugios']); y += 40
    for k, des in zip("GFDCO", t['refdes']):
        ls = textwrap.wrap(des, 58)
        text(px, y, [R[k]], 12.5, TI, 800, "start", halo=False)
        for j, l in enumerate(ls): text(px+100, y+j*16, [l], 12, TI, 500, "start", halo=False)
        y += len(ls)*16+5
    titulo(y+12, t['h_senales']); y += 48
    o.append(f'<path d="M{px+4},{y+10} L{px+16},{y-10} L{px+28},{y+10} z" fill="{RO}" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>'); text(px+44, y+1, [t['s_base']], 12.5, TI, 500, "start", halo=False)
    o.append(f'<path d="M0,-10 L10,8 L-10,8 z" fill="#ffd23f" stroke="{TI}" stroke-width="2" stroke-linejoin="round" transform="translate({px+250},{y+1})"/>'); text(px+270, y+1, [t['s_esc']], 12.5, TI, 500, "start", halo=False)
    y += 30
    o.append(f'<path d="M{px+4},{y} L{px+16},{y-11} L{px+28},{y} z" fill="{TI}"/><rect x="{px+8}" y="{y}" width="16" height="10" fill="#fff" stroke="{TI}" stroke-width="2"/>'); text(px+44, y+1, [t['s_ref']], 12.5, TI, 500, "start", halo=False)
    o.append(f'<path d="M{px+240},{y+9} L{px+250},{y-9} L{px+260},{y+9} z" fill="#e3a81c" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>'); text(px+270, y+1, [t['s_alto']], 12.5, TI, 500, "start", halo=False)
    y += 30
    o.append(f'<line x1="{px+10}" y1="{y+10}" x2="{px+10}" y2="{y-12}" stroke="{TI}" stroke-width="3"/><path d="M{px+10},{y-12} L{px+28},{y-6} L{px+10},{y} z" fill="#c4372c" stroke="{TI}" stroke-width="1.6"/>'); text(px+44, y+1, [t['s_cumbre']], 12.5, TI, 500, "start", halo=False)
    o.append(f'<circle cx="{px+250}" cy="{y+1}" r="7" fill="{HALO}" stroke="{TI}" stroke-width="3"/><circle cx="{px+250}" cy="{y+1}" r="2.3" fill="{TI}"/>'); text(px+270, y+1, [t['s_hito']], 12.5, TI, 500, "start", halo=False)
    y += 30
    o.append(f'<line x1="{px}" y1="{y+1}" x2="{px+48}" y2="{y+1}" stroke="#8a6d3b" stroke-width="13" stroke-linecap="round"/><line x1="{px}" y1="{y+1}" x2="{px+48}" y2="{y+1}" stroke="#f0e2b6" stroke-width="9" stroke-linecap="round"/>')
    for i, col in enumerate(CUATRO): o.append(f'<rect x="{px+3+i*11}" y="{y-5}" width="8" height="12" rx="2" fill="{col}" stroke="{HALO}" stroke-width="1.4"/>')
    text(px+62, y+1, [t['s_cf']], 12.2, TI, 500, "start", halo=False)
    titulo(y+40, t['h_sube']); y += 78
    for i, r_ in enumerate(t['reglas']):
        ls = textwrap.wrap(r_, 65)
        o.append(f'<circle cx="{px+13}" cy="{y}" r="11" fill="{TI}"/>'); text(px+13, y+1, [str(i+1)], 11.5, "#fff", 800, halo=False)
        for j, l in enumerate(ls): text(px+36, y+j*16, [l], 12.6, TI, 500, "start", halo=False)
        y += len(ls)*16+8
    o.append('</svg>')
    return '\n'.join(o), y


def pagina(lang):
    t = T[lang]
    svg, fin = escena(t)
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="UTF-8"><title>A6</title>
<link rel="stylesheet" href="_base.css">
<style>
  .figure {{ padding: 0; background: var(--bg); }}
  .figure-body {{ justify-content: center; }}
  .figure-body svg {{ display: block; height: 1000px; width: auto; }}
</style>
</head><body>
<!-- {t['html_titulo']} · generado por specs/figuras-fuente/a06-montana.py; no se edita a mano -->
<div class="figure">
  <div class="figure-body">
{svg}
  </div>
</div>
</body></html>
''', fin


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--lang', choices=['es', 'en'])
    a = ap.parse_args()
    for lang in ([a.lang] if a.lang else ['es', 'en']):
        html, fin = pagina(lang)
        with open(SALIDA[lang], 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'→ {os.path.relpath(SALIDA[lang], AQUI)} (panel hasta y = {fin:.0f} de 1200)')

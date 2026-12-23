#!/usr/bin/env python3
"""Tapas de imprenta (contratapa + lomo + portada en un PDF) de los cuatro libros, edición ES.

Uso:
  build-tapas.py [libro ...] [--paginas rte=112 ...] [--lomo rte=0.35 ...]
                 [--sangrado 0.125] [--imprenta lulu] [--salida DIR]
                 [--lectura sube|baja] [--sin-numeral muerte ...]
  → <salida>/tapa-<libro>-es-<imprenta>.pdf  (por omisión, _dist/, que git ignora)
    <salida>/lomos-juntos.png · <salida>/tapas-muestra.png  (con los cuatro libros)
Medidas en pulgadas; --sangrado y --lomo aceptan también milímetros («3mm»).
Ejemplo para otra imprenta, con los lomos de su calculadora:
  build-tapas.py --imprenta otra --sangrado 3mm --lomo muerte=7mm rte=8mm aura=15mm agencydomains=27mm
(sale en RGB: la conversión a CMYK es un paso posterior).

Requisitos de Lulu, rústica 6×9, leídos el 2026-12-23 en:
  [G] Lulu Book Creation Guide (PDF fechado 2026-01-21):
      https://assets.lulu.com/media/guides/en/lulu-book-creation-guide.pdf
      p. 24  un solo PDF de una página: contratapa, lomo y portada; sangrado de
             0,125"; margen de seguridad de 0,5"; fuentes incrustadas; imágenes de
             300 a 600 ppp; transparencias acopladas; sin marcas de corte.
      p. 13  lomo = páginas / 444 + 0,06".
      p. 17  texto del lomo a 0,125" o más de cada borde; sin texto con 80 páginas
             o menos; el lomo, del mismo color que el resto de la tapa.
      p. 18  el código de barras de su ejemplo va abajo a la derecha de la
             contratapa, junto al lomo. La guía no da su medida.
      p. 5-6 RGB (sRGB) o CMYK.
  [D] Common Retail Distribution Rejection Reasons (modificado 2026-11-25):
      https://help.lulu.com/en/support/solutions/articles/64000295259
      Para vender por distribuidores: código de 2,5 × 1,7" con su blanco incluido, a
      0,25" o más de los bordes; sin texto en el lomo con menos de 100 páginas;
      texto del lomo a 0,0625" o más de cada borde (rige aquí el 0,125" de [G]).

Lomo: el texto se lee de abajo hacia arriba, la costumbre de los libros en español;
--lectura baja lo invierte. Si no cabe un título de CUERPO_MIN con las reglas de [G]
y [D], el lomo lleva solo el número romano y la pila de colores.

Los textos no se escriben aquí: la portada sale del HTML aprobado y la contratapa,
del resumen canónico de cada libro (2-minutos.md; el Libro I no tiene ese archivo y su
resumen «en 2 minutos» vive en site/es/index.html).

Requiere: weasyprint (o uvx), poppler, python3 con Pillow ≥ 11.
"""
import argparse, html, pathlib, re, shutil, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageFont, ImageMath

AQUI = pathlib.Path(__file__).resolve().parent
SRC = AQUI.parent.parent
FUENTES = SRC / "_fonts/stix-two"
ANCHO, ALTO = 6.0, 9.0
SEGURIDAD = 0.5
MARGEN_LOMO = 0.125          # [G p. 17]
PAGINAS_MIN_TEXTO = 100      # [D]; [G p. 17] pide más de 80
CUERPO_TITULO, CUERPO_MIN = 21.0, 9.0   # pt
BARRAS = (2.5, 1.7)          # [D], blanco incluido
PPP = 305                    # Lulu pide de 300 a 600 [G p. 24]
CREMA = (246, 239, 226)
LADO_CONTRA = 0.68           # margen lateral del texto de la contratapa
TRANSICION = 0.9             # ancho, desde el lomo, en que la contratapa llega a su tono
PIE_Y = 6.5                  # altura a la que empiezan el pie y el código de barras

# páginas: las de los interiores compuestos por build-print.sh
# parrafos: cuáles del resumen van en la contratapa
LIBROS = {
    "muerte": dict(tomo="I", paginas=92, titulo="La muerte del software como lo conocemos",
        portada="muerte/portada.html", parrafos=(1, 2), filete="#c98a6b",
        fondo=((46, 45, 43), (29, 28, 27), (20, 19, 18))),
    "rte": dict(tomo="II", paginas=112, titulo="La Organización en Tiempo Real",
        portada="trilogia/portada/rte-es.html", parrafos=(1, 2), filete="#3a2a22",
        fondo=((201, 130, 98), (176, 106, 76), (147, 85, 59))),
    "aura": dict(tomo="III", paginas=236, titulo="AURA",
        portada="trilogia/portada/aura-es.html", parrafos=(1, 3), filete="#2d3a2e",
        fondo=((127, 158, 130), (102, 135, 106), (81, 111, 85))),
    "agencydomains": dict(tomo="IV", paginas=434, titulo="AgencyDomains",
        portada="trilogia/portada/agencydomains-es.html", parrafos=(1, 2), filete="#e9c46a",
        fondo=((134, 109, 158), (110, 86, 136), (88, 67, 112))),
}


def falla(msj):
    sys.exit(f"✗ {msj}")


def pulgadas(s):
    return float(s[:-2]) / 25.4 if s.endswith("mm") else float(s)


# --- Color --------------------------------------------------------------------
def mezcla(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def tono(fondo, t):
    """Color del degradado aprobado (0 %, 55 %, 100 %) en la posición t."""
    t = min(1, max(0, t))
    return mezcla(fondo[0], fondo[1], t / .55) if t <= .55 else mezcla(fondo[1], fondo[2], (t - .55) / .45)


def luminancia(c):
    lin = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in (x / 255 for x in c)]
    return .2126 * lin[0] + .7152 * lin[1] + .0722 * lin[2]


def contraste(a, b):
    x, y = sorted((luminancia(a), luminancia(b)))
    return (y + .05) / (x + .05)


def css(c):
    return "#%02x%02x%02x" % tuple(round(v) for v in c)


SX, SY = .139173, .990268   # dirección de linear-gradient(172deg)
LARGO = ANCHO * SX + ALTO * SY


def pos(x, y):
    """Posición en el degradado, con (x, y) desde la esquina superior izquierda de la portada."""
    return ((x - ANCHO / 2) * SX + (y - ALTO / 2) * SY) / LARGO + .5


def oscuro(fondo):
    """Cuánto se oscurece la contratapa para que el texto corrido llegue a 5:1."""
    k = 1.0
    while contraste(CREMA, tuple(v * k for v in tono(fondo, .4))) < 5:
        k -= .01
    return k


def tono_contra(fondo, k, t):
    return tuple(v * k for v in tono(fondo, .4 + .6 * min(1, max(0, t))))


def contraste_contra(fondo, y=1.0):
    """El peor contraste del texto corrido: arriba, en el extremo de la línea junto al lomo."""
    k = oscuro(fondo)
    m = min(1, LADO_CONTRA / TRANSICION); m = m * m * (3 - 2 * m)
    return contraste(CREMA, mezcla(tono(fondo, pos(-LADO_CONTRA, y)), tono_contra(fondo, k, y / ALTO), m))


def pinta_fondo(fondo, lomo, sangrado, ruta):
    """Portada y lomo: el degradado aprobado. Contratapa: el mismo tono, que se va
    oscureciendo desde el lomo sin corte en el pliegue. Imagen a 305 ppp, con un grano
    de un nivel contra las bandas; así el PDF no lleva transparencias."""
    W, H = 2 * (ANCHO + sangrado) + lomo, ALTO + 2 * sangrado
    w, h = round(W * PPP), round(H * PPP)
    x0 = sangrado + ANCHO + lomo          # pliegue de la portada
    k = oscuro(fondo)
    fila = Image.new("F", (w, 1)); fila.putdata([(i + .5) / w * W - x0 for i in range(w)])
    col = Image.new("F", (1, h)); col.putdata([(j + .5) / h * H - sangrado for j in range(h)])
    X, Y = fila.resize((w, h)), col.resize((w, h))
    grano = Image.effect_noise((w, h), 60).convert("F")
    canales = []
    for c in range(3):
        a, b, d = (f[c] for f in fondo)

        def f(v, a=a, b=b, d=d):
            X, Y, G = v["X"], v["Y"], v["G"]

            def grad(t):
                t1 = v["min"](t / .55, 1.0)
                t2 = v["max"]((t - .55) / .45, 0.0)
                return a + (b - a) * t1 + (d - b) * t2

            def recorta(t):
                return v["min"](v["max"](t, 0.0), 1.0)
            t = recorta(((X - ANCHO / 2) * SX + (Y - ALTO / 2) * SY) / LARGO + .5)
            tc = recorta(Y / ALTO)
            m = recorta((X * -1.0 - lomo) / TRANSICION)
            m = m * m * (3.0 - m * 2.0)       # arranca plano en el pliegue
            sol = grad(t) * (1.0 - m) + grad(tc * .6 + .4) * k * m
            return v["convert"](sol + (G - 128.0) / 120.0 + .5, "L")
        canales.append(ImageMath.lambda_eval(f, X=X, Y=Y, G=grano))
    Image.merge("RGB", canales).save(ruta, dpi=(PPP, PPP))
    return k


# --- Textos -------------------------------------------------------------------
def parrafos(libro):
    """Los párrafos del resumen canónico, textuales, como HTML."""
    if libro == "muerte":
        s = (SRC.parent / "site/es/index.html").read_text()
        m = re.search(r'class="bck">La muerte del software como lo conocemos[^<]*</p>(.*?)</div>', s, re.S)
        if not m:
            falla("no encontré el resumen del Libro I en site/es/index.html")
        return re.findall(r"<p>(.*?)</p>", m.group(1), re.S)
    ps = [p.strip() for p in (SRC / libro / "2-minutos.md").read_text().split("\n\n")]
    ps = [html.escape(p, quote=False) for p in ps if p and p[0] not in "#>"]
    ps = [re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p) for p in ps]
    ps = [re.sub(r"\*(.+?)\*", r"<em>\1</em>", p) for p in ps]
    return ps


def portada(libro):
    s = (SRC / LIBROS[libro]["portada"]).read_text()
    m = re.search(r'<section class="portada">(.*)</section>', s, re.S)
    if not m:
        falla(f"no encontré la portada aprobada de {libro}")
    return m.group(1)


def ancho_texto(texto, cuerpo, archivo="STIXTwoText-Regular.otf"):
    return ImageFont.truetype(str(FUENTES / archivo), 1000).getlength(texto) * cuerpo / 1000


# --- Composición --------------------------------------------------------------
TITULO_LARGO = 2.95          # pulgadas de lomo reservadas al título
CSS = (AQUI / "tapas.css")


def cuerpo_lomo(libro, lomo, paginas):
    """Cuerpo del título en el lomo, o 0 si las reglas no dejan texto legible."""
    util = (lomo - 2 * MARGEN_LOMO) * 72
    c = min(CUERPO_TITULO, util / .98)    # .98 em: de la ascendente a la descendente, centrado en mayúsculas
    c = min(c, CUERPO_TITULO * TITULO_LARGO * 72 / ancho_texto(LIBROS[libro]["titulo"], CUERPO_TITULO))
    return c if paginas >= PAGINAS_MIN_TEXTO and c >= CUERPO_MIN else 0


def girado(texto, clase, cuerpo, y, lomo, lectura):
    """Texto girado que arranca en y (pulgadas desde el corte superior)."""
    giro = -90 if lectura == "sube" else 90
    # caja de alto = lomo; el texto se centra por sus mayúsculas (0,655 em)
    f = ImageFont.truetype(str(FUENTES / "STIXTwoText-Regular.otf"), 1000)
    asc, desc = f.getmetrics()
    baja = (.655 / 2 - (asc - desc) / 2000) * cuerpo / 72
    if lectura == "sube":
        izq, arriba, origen = baja, y, "0 0"
    else:
        izq, arriba, origen = lomo - baja, y, "0 0"
    return (f'<div class="g {clase}" style="left:{izq:.4f}in;top:{arriba:.4f}in;height:{lomo:.4f}in;'
            f'line-height:{lomo:.4f}in;font-size:{cuerpo:.2f}pt;transform-origin:{origen};'
            f'transform:rotate({giro}deg)">{texto}</div>')


SIN_BARRAS = False


def compone(libro, lomo, sangrado, paginas, lectura, numeral, fondo_png, tinta=False):
    L = LIBROS[libro]; F = L["fondo"]; k = oscuro(F)
    W, H = 2 * (ANCHO + sangrado) + lomo, ALTO + 2 * sangrado
    sobre = lambda y, a: css(mezcla(tono(F, pos(1.5, y)), CREMA, a))   # sin transparencias en el PDF
    n = list(LIBROS).index(libro) + 1

    # Lomo
    pila_w = min(lomo * 72 - 10, 26)
    lomo_html = f'<div class="l-num">{L["tomo"]}</div>' if numeral else ""
    lomo_html += f'<div class="l-pila" style="left:{(lomo*72-pila_w)/2:.2f}pt;width:{pila_w:.2f}pt">' + "".join(
        f'<span class="b b{i}{" propio" if i == n else ""}" style="top:{(i-1)*7.6:.1f}pt"></span>' for i in range(1, 5)) + "</div>"
    cuerpo = cuerpo_lomo(libro, lomo, paginas)
    if cuerpo:
        esc = min(1, cuerpo / 15)
        y_t, y_a, y_s = (4.98, 6.98, 8.22) if lectura == "sube" else (2.02, 5.25, 7.42)
        lomo_html += girado(L["titulo"], "l-tit", cuerpo, y_t, lomo, lectura)
        lomo_html += girado("César Obach-Renner", "l-aut", 12 * esc, y_a, lomo, lectura)
        lomo_html += girado("Soveria Press", "l-sel", 9.5 * esc, y_s, lomo, lectura)

    # Contratapa
    todos = parrafos(libro)
    texto = "".join(f"<p>{todos[i-1]}</p>" for i in L["parrafos"])
    apagado = css(mezcla(tono_contra(F, k, .85), CREMA, .74))
    serie = "".join(
        f'<div class="s{" actual" if i == n else ""}"><span class="s-b b{i}"></span>'
        f'<span class="s-n">{x["tomo"]}</span>{x["titulo"].replace(" como", "<br>como")}</div>'
        for i, x in enumerate(LIBROS.values(), 1))
    lineas = css(mezcla(tono(F, .08), CREMA, .35)), css(mezcla(tono(F, .92), CREMA, .35))
    bandas = "" if tinta else (
        f'<div class="banda" style="top:{sangrado+.58}in;border-color:{lineas[0]}"></div>'
        f'<div class="banda" style="top:{sangrado+ALTO-.58-.075}in;border-color:{lineas[1]}"></div>')
    barras = "" if (tinta or SIN_BARRAS) else '<div class="barras"></div>'
    img = "" if tinta else f'<img class="fondo" src="{fondo_png}" style="width:{W+.014:.4f}in;height:{H+.014:.4f}in">'
    fuentes = "".join(
        f'@font-face{{font-family:"STIX Tapa";src:url("{(FUENTES/a).as_uri()}");font-weight:{p};font-style:{e}}}'
        for a, p, e in (("STIXTwoText-Regular.otf", 400, "normal"), ("STIXTwoText-Italic.otf", 400, "italic"),
                        ("STIXTwoText-Bold.otf", 700, "normal"), ("STIXTwoText-BoldItalic.otf", 700, "italic")))
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>{L['titulo']} — tapa</title><meta name="author" content="César Obach-Renner"><style>
{fuentes}
{CSS.read_text()}
@page {{ size:{W:.5f}in {H:.5f}in; margin:0 }}
.pliego {{ width:{W:.5f}in; height:{H:.5f}in }}
.contra {{ left:{sangrado}in; top:{sangrado}in }}
.lomo {{ left:{sangrado+ANCHO}in; top:{sangrado}in; width:{lomo:.5f}in }}
.portada {{ left:{sangrado+ANCHO+lomo:.5f}in; top:{sangrado}in }}
.p-serie {{ color:{sobre(1, .84)} }} .p-sep {{ color:{sobre(1, .6)} }}
.p-sello, .p-sello .p-sep {{ color:{sobre(8, .8)} }} .p-sub {{ color:{sobre(5, .84)} }}
.p-filete {{ border-top-color:{L['filete']} }}
.c-serie, .s, .c-web {{ color:{apagado} }}
.c-texto {{ left:{LADO_CONTRA}in; right:{LADO_CONTRA}in }}
.c-pie {{ left:{LADO_CONTRA}in; top:{PIE_Y}in; height:{BARRAS[1]}in }}
.barras {{ width:{BARRAS[0]}in; height:{BARRAS[1]}in; top:{PIE_Y}in; right:{SEGURIDAD}in }}</style></head><body class="libro-{libro}{' tinta' if tinta else ''}"><div class="pliego">{img}{bandas}
<section class="contra"><div class="c-texto">{texto}</div>
<div class="c-pie"><p class="c-serie">Trilogía del Mundo Agentivo</p>{serie}<p class="c-web">agencydomains.org</p></div>
{barras}</section>
<section class="lomo">{lomo_html}</section>
<section class="portada">{portada(libro)}</section></div></body></html>"""


def weasy(html_, pdf):
    wp = ["weasyprint"] if shutil.which("weasyprint") else ["uvx", "--from", "weasyprint", "weasyprint"]
    f = pdf.with_suffix(".html"); f.write_text(html_)
    subprocess.run([*wp, "-q", str(f), str(pdf)], check=True)


def png(pdf, ppp, tmp):
    base = tmp / f"{pdf.stem}-{ppp}"
    subprocess.run(["pdftoppm", "-r", str(ppp), "-png", "-singlefile", str(pdf), str(base)], check=True)
    return Image.open(f"{base}.png").convert("RGB")


# --- Guardias -----------------------------------------------------------------
def revisa(libro, pdf, pdf_tinta, lomo, sangrado, cuerpo, tmp):
    W, H = 2 * (ANCHO + sangrado) + lomo, ALTO + 2 * sangrado
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    w, h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info).groups())
    if not re.search(r"Pages:\s+1\n", info):
        falla(f"{pdf.name}: no tiene una sola página")
    if abs(w - W * 72) > .1 or abs(h - H * 72) > .1:
        falla(f"{pdf.name}: mide {w}×{h} pt y debía medir {W*72:.2f}×{H*72:.2f}")
    fu = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    if not fu or any(l.split()[-5] != "yes" for l in fu):
        falla(f"{pdf.name}: fuentes sin incrustar")
    # El fondo cubre el pliego a 300-600 ppp; si se dibujara a otra escala, aquí se ve
    img = subprocess.run(["pdfimages", "-list", str(pdf)], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    if len(img) != 1 or not all(300 <= int(v) <= 600 for v in img[0].split()[12:14]):
        falla(f"{pdf.name}: el fondo no está entre 300 y 600 ppp: {img}")
    # Tinta sin fondo ni bandas: distancia real de cada cara a sus bordes.
    r = 400
    im = ImageChops.invert(png(pdf_tinta, r, tmp).convert("L")).point(lambda v: 255 if v > 40 else 0)
    x1, x2 = sangrado + ANCHO, sangrado + ANCHO + lomo
    out = {}
    for cara, a, b in (("contratapa", 0, x1), ("lomo", x1, x2), ("portada", x2, W)):
        caja = im.crop((round(a * r), 0, round(b * r), im.height)).getbbox()
        izq, der = caja[0] / r, (b - a) - caja[2] / r
        if cara == "contratapa": izq -= sangrado
        if cara == "portada": der -= sangrado
        out[cara] = (izq, der, caja[1] / r - sangrado, H - sangrado - caja[3] / r)
        if cara != "lomo" and min(out[cara]) < SEGURIDAD - .005:
            falla(f"{pdf.name}: {cara} invade el margen de seguridad: {out[cara]}")
    # Nada puede entrar en la zona del código de barras, ni rozarla (0,08")
    bx, by = x1 - SEGURIDAD - BARRAS[0] - .08, sangrado + PIE_Y - .08
    if im.crop((round(bx * r), round(by * r), round(x1 * r), im.height)).getbbox():
        falla(f"{pdf.name}: hay texto en la zona del código de barras")
    # Texto girado: todo lo que cae bajo la pila
    t = im.crop((round(x1 * r), round((sangrado + 1.85) * r), round(x2 * r), im.height)).getbbox()
    num = im.crop((round(x1 * r), 0, round(x2 * r), round((sangrado + 1.13) * r))).getbbox()
    margen = lambda c: min(c[0] / r, lomo - c[2] / r) if c else None
    if cuerpo and margen(t) < MARGEN_LOMO - .003:
        falla(f"{pdf.name}: texto del lomo a {margen(t):.3f}\" del pliegue")
    return out, margen(t), margen(num)


def laminas(hechas, salida, tmp):
    gris = (226, 223, 217)
    r = 300     # 1:1 al imprimirla; el PNG lleva su resolución
    caras, tapas = [], []
    for pdf, lomo, s in hechas:
        im = png(pdf, r, tmp)
        im = im.crop((round(s * r), round(s * r), im.width - round(s * r), im.height - round(s * r)))
        caras.append(im.crop((round(ANCHO * r), 0, round((ANCHO + lomo) * r), im.height)))
        tapas.append(im.resize((round(im.width * 110 / r), round(im.height * 110 / r)), Image.LANCZOS))
    sep, borde = 5, 120
    lam = Image.new("RGB", (sum(c.width + sep for c in caras) - sep + 2 * borde, caras[0].height + 2 * borde), gris)
    x = borde
    for c in caras:
        lam.paste(c, (x, borde)); x += c.width + sep
    lam.save(salida / "lomos-juntos.png", dpi=(r, r))
    r = 110
    cw, ch, m = max(i.width for i in tapas), max(i.height for i in tapas), 60
    lam = Image.new("RGB", (2 * cw + 3 * m, 2 * ch + 3 * m), gris)
    for n, i in enumerate(tapas):
        lam.paste(i, (m + (n % 2) * (cw + m) + (cw - i.width) // 2, m + (n // 2) * (ch + m)))
    lam.save(salida / "tapas-muestra.png", dpi=(r, r))


def pares(lista, conv):
    d = {}
    for p in lista:
        k, _, v = p.partition("=")
        if k not in LIBROS or not v:
            falla(f"se esperaba libro=valor, llegó «{p}»")
        d[k] = conv(v)
    return d


def main():
    ap = argparse.ArgumentParser(description="Tapas de imprenta 6×9, edición ES")
    ap.add_argument("libros", nargs="*", help="muerte rte aura agencydomains (por omisión, los cuatro)")
    ap.add_argument("--paginas", nargs="+", default=[], metavar="libro=N")
    ap.add_argument("--lomo", nargs="+", default=[], metavar="libro=ancho", help="reemplaza la fórmula de Lulu")
    ap.add_argument("--sangrado", type=pulgadas, default=.125)
    ap.add_argument("--imprenta", default="lulu", help="sufijo del archivo")
    ap.add_argument("--lectura", choices=("sube", "baja"), default="sube")
    ap.add_argument("--sin-numeral", nargs="+", default=[], metavar="libro", help="lomo solo con la pila de colores")
    ap.add_argument("--sin-barras", action="store_true", help="sin el recuadro del código de barras (ejemplar sin ISBN)")
    ap.add_argument("--salida", type=pathlib.Path, default=AQUI / "_dist")
    a = ap.parse_args()
    global SIN_BARRAS
    SIN_BARRAS = a.sin_barras
    for l in [*a.libros, *a.sin_numeral]:
        if l not in LIBROS:
            falla(f"libro desconocido: {l}")
    libros = [l for l in LIBROS if not a.libros or l in a.libros]
    pags, lomos = pares(a.paginas, int), pares(a.lomo, pulgadas)
    a.salida.mkdir(parents=True, exist_ok=True)
    hechas = []
    with tempfile.TemporaryDirectory(prefix="tapas-") as t:
        tmp = pathlib.Path(t)
        for l in libros:
            p = pags.get(l, LIBROS[l]["paginas"])
            lomo = lomos.get(l, p / 444 + .06)          # [G p. 13]
            fondo = tmp / f"{l}.png"
            pinta_fondo(LIBROS[l]["fondo"], lomo, a.sangrado, fondo)
            args = (l, lomo, a.sangrado, p, a.lectura, l not in a.sin_numeral, fondo.as_uri())
            pdf, tinta = tmp / f"tapa-{l}-es-{a.imprenta}.pdf", tmp / f"{l}-tinta.pdf"
            weasy(compone(*args), pdf); weasy(compone(*args, tinta=True), tinta)
            c = cuerpo_lomo(l, lomo, p)
            m, mt, mn = revisa(l, pdf, tinta, lomo, a.sangrado, c, tmp)
            final = a.salida / pdf.name; shutil.copy(pdf, final)
            hechas.append((final, lomo, a.sangrado))
            F = LIBROS[l]["fondo"]
            print(f"✓ {final}\n  {p} páginas · lomo {lomo:.3f}\" ({lomo*25.4:.2f} mm) · PDF "
                  f"{2*(ANCHO+a.sangrado)+lomo:.3f} × {ALTO+2*a.sangrado:.3f}\"")
            print("  lomo: " + (f"texto a {c:.1f} pt, a {mt:.3f}\" del pliegue" if c else "sin texto")
                  + (f" · numeral a {mn:.3f}\"" if mn else " · sin numeral"))
            print(f"  tinta al borde más cercano: contratapa {min(m['contratapa']):.3f}\" · portada {min(m['portada']):.3f}\"")
            print(f"  contraste: contratapa {contraste_contra(F):.1f}:1 o más · "
                  f"título de portada {contraste((243, 236, 223), tono(F, .3)):.1f}:1")
        if len(hechas) == len(LIBROS):
            laminas(hechas, a.salida, tmp)
            print(f"✓ {a.salida}/lomos-juntos.png · tapas-muestra.png")


main()

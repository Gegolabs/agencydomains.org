#!/bin/bash
# Construye el interior de imprenta (edición ES) de uno de los cuatro libros:
# 6×9 pulgadas (US Trade), dos caras, capítulos y partes en página impar, FDL 1.3
# íntegra como apéndice, portadilla y créditos. Sin la tapa: va en otro archivo.
#
# Uso: build-print.sh <muerte|rte|aura|agencydomains>
#   → src/<libro>/_dist/<Nombre>-imprenta-6x9-<versión>.pdf
# Cada libro tiene su atajo: src/<libro>/_build/build-print.sh
#
# Requisitos de Lulu (rústica, perfect bound), leídos el 2026-12-23 en:
#   [G] Lulu Book Creation Guide (PDF fechado 2026-01-21), pp. 9-11, 13 y 23:
#       https://assets.lulu.com/media/guides/en/lulu-book-creation-guide.pdf
#   [P] PDF Creation Settings (modificado 2024-10-03):
#       https://help.api.lulu.com/en/support/solutions/articles/64000254609-pdf-creation-settings
#   · Página: 6×9" si nada llega al borde; Lulu agrega el sangrado de 0,125" [G p. 10-11].
#     (Con sangrado serían 6,25×9,25"; estos interiores no llevan nada a sangre.)
#   · Margen de seguridad ≥ 0,5" en todo el contenido; lomo ≥ 0,2" [G p. 23].
#   · Margen interior total RECOMENDADO según páginas [G p. 9]: tabla en interior_lulu().
#   · Fuentes incrustadas; transparencias acopladas; imágenes de 300 a 600 ppp;
#     una página por hoja; sin contraseña ni marcas de corte [G p. 23].
#   · Lomo en rústica: páginas / 444 + 0,06" [G p. 13]. Rústica: mínimo 32 páginas.
#   · Con 80 páginas o menos, sin texto en el lomo [G p. 17].
# El margen depende de las páginas y las páginas del margen: se compila hasta
# que el tramo se estabiliza. La caja incluye cabecera y pie, así que nada
# impreso queda fuera de los márgenes.
#
# Campos que aún no existen (vacíos → hueco marcado «PENDIENTE» en los créditos):
#   ISBN=978-...  COPYRIGHT='© 2026 …'
# Figuras: si existe la variante de imprenta (src/<libro>/figuras-imprenta/, en AURA
# src/aura/specs/figuras-imprenta/) se usa en lugar de la de pantalla. Se rehacen con
# figuras-render.py <libro>; la medición está en figuras-medicion.md.
# GIRAR_FIGURAS=todas (o una lista de prefijos) cambia qué figuras SIN variante van
# giradas a página completa.
# El DOI de concepto se lee de site/es/index.html (DOI_CONCEPTO lo reemplaza).
#
# Requiere: pandoc, xelatex (TeX Live con tcolorbox, titlesec, fvextra y silabeo
# español), python3 con Pillow, poppler, bc y las tipografías de src/_fonts/.
set -euo pipefail
IMPRENTA="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
SRC="$( dirname "$IMPRENTA" )"
LIBRO="${1:?uso: build-print.sh <muerte|rte|aura|agencydomains>}"
LIBRO_DIR="$SRC/$LIBRO"
[ -d "$LIBRO_DIR/_build" ] || { echo "✗ no existe el libro $LIBRO" >&2; exit 2; }
cd "$LIBRO_DIR"
VERSION=$(grep -m1 -oE "^## v[0-9]+\.[0-9]+(\.[0-9]+)?" CHANGELOG.md | cut -d" " -f2)
SITIO="$SRC/../site/es/index.html"
mkdir -p _dist
TMP="$(mktemp -d -t imprenta-XXXXXX)"
trap 'rm -rf "$TMP"' EXIT
CUERPO="$TMP/cuerpo.md"; PRE="$TMP/pre.tex"; POST="$TMP/post.tex"
FIGS="_dist/_figuras-imprenta"

# --- Lo propio de cada libro -------------------------------------------------
FORMATO=markdown; EXTRA=(); LIC=""; GIRAR=""; TOCDEPTH=1; PORTADILLA=""; FM=contenido/00-frontmatter.md
trilogia() {   # del frontmatter solo sobrevive «La trilogía», como capítulo
  awk '/^## La trilogía/{f=1} /^(# |## Licencia)/{f=0} f' "$1" | sed '1s/^## /# /'
}
desde_prefacio() { sed -n '/^# Prefacio/,$p' "$1"; }
case "$LIBRO" in
  muerte)
    EXTRA=(-H "$IMPRENTA/pies-sin-numero.tex")   # sus pies ya dicen «Figura 1 ·»
    PORTADILLA='La muerte del software\\ \LARGE como lo conocemos'
    NOMBRE=MuerteDelSoftware; TOMO=I; TITULO="La muerte del software como lo conocemos"
    FORMATO=markdown-tex_math_dollars; GIRAR=oda-functional,oda-component   # © TM Forum: no se redibujan
    LIC="Las figuras 1 y 2 son © TM Forum y quedan fuera de esta licencia."
    MD="$TMP/libro.md"   # mismo orden que _build/libro.sh; la dedicatoria va aparte
    for f in contenido/{00-frontmatter,prefacio}.md contenido/0[1-9]-*.md contenido/{epilogo,glosario,referencias,colofon}.md; do
      cat "$f"; printf '\n\n'
    done | sed 's#<!--.*-->##g' > "$MD"
    RAICES=(figuras _build _dist) ;;   # las rutas del libro son ../figuras/
  rte)
    NOMBRE=OrganizacionTiempoReal; TOMO=II; TITULO="La Organización en Tiempo Real"
    PORTADILLA='La Organización\\ en Tiempo Real'
    EXTRA=(-H _build/header-fusion.tex --lua-filter=_build/teaser.lua)
    bash _build/concat.sh; MD="_dist/$NOMBRE-$VERSION.md"; RAICES=(.) ;;
  aura)
    NOMBRE=AURA; TOMO=III; TITULO="AURA"; TOCDEPTH=2
    # La fuente pega 19 listas a su párrafo, sin línea en blanco; en Markdown de
    # pandoc eso las vuelve texto corrido con guiones. Aquí se leen como listas.
    FORMATO=markdown+lists_without_preceding_blankline
    bash _build/concat.sh; MD="_dist/$NOMBRE-$VERSION.md"; RAICES=(specs .) ;;
  agencydomains)
    NOMBRE=AgencyDomains; TOMO=IV; TITULO="AgencyDomains"; TOCDEPTH=2
    LIC="La sección invariante es el Prefacio."
    bash _build/concat.sh; MD="_dist/$NOMBRE-$VERSION-humanos.md"; RAICES=(.) ;;
  *) echo "✗ libro desconocido: $LIBRO" >&2; exit 2 ;;
esac
PDF="_dist/$NOMBRE-imprenta-6x9-$VERSION.pdf"

# Título, subtítulo, autor, editorial, edición y cita: del frontmatter del libro.
campo() { grep -m1 "^\*\*$1:\*\*" "$FM" | sed -E 's/^\*\*[^*]*\*\* *//; s/\\$//; s/ *$//'; }
SUBTITULO="$(grep -m1 '^### ' "$FM" | cut -c5-)"
AUTOR="$(campo Autor)"; EDITOR_="$(campo Editor)"; EDICION="$(campo Edición)"
CITA="$(grep -m1 -E '^>? ?Obach-Renner, César' "$FM" | sed 's/^> //; s/\\$//' | pandoc -t latex --wrap=none)"
grep -qxF "# $TITULO" "$FM" || { echo "✗ el título «$TITULO» no es el del frontmatter" >&2; exit 1; }
for v in SUBTITULO AUTOR EDITOR_ EDICION CITA; do
  [ -n "${!v}" ] || { echo "✗ no encontré $v en $FM" >&2; exit 1; }
done
DOI="${DOI_CONCEPTO:-$(grep -F "/$NOMBRE-" "$SITIO" | grep -m1 -oE 'doi\.org/10\.5281/zenodo\.[0-9]+' | head -1 | cut -d/ -f2-)}"

# --- Cuerpo ------------------------------------------------------------------
{ trilogia "$MD"; echo; desde_prefacio "$MD"; } > "$CUERPO"
[ "$(wc -l < "$CUERPO")" -gt 100 ] || { echo "✗ el cuerpo quedó vacío (¿cambió el ancla «# Prefacio»?)" >&2; exit 1; }
if [ "$LIBRO" = rte ]; then   # teasers → cajateaser, como en build-pdf.sh
  perl -0777 -i -pe 's{^> \*\*Lo que acabas de ver:\*\*\n>\n> ([^\n]*)\n>\n> \*(El comentario de esta escena: [^\n]*?)\.?\*\n}{::: {.cajateaser comentario="$2"}\n$1\n:::\n}gm' "$CUERPO"
fi
rm -rf "$FIGS"
python3 "$IMPRENTA/figuras.py" "$CUERPO" "$FIGS" "${RAICES[@]}" --girar="${GIRAR_FIGURAS-$GIRAR}"

# --- Portadilla, créditos y dedicatoria --------------------------------------
{ cat <<EOF
\\newcommand*{\\imprSerie}{Trilogía del Mundo Agentivo · ${TOMO}}
\\newcommand*{\\imprTitulo}{${TITULO}}
\\newcommand*{\\imprTituloPortadilla}{${PORTADILLA:-$TITULO}}
\\newcommand*{\\imprSubtitulo}{${SUBTITULO}}
\\newcommand*{\\imprAutor}{${AUTOR}}
\\newcommand*{\\imprEditor}{${EDITOR_}}
\\newcommand*{\\imprEdicion}{${EDICION}}
\\newcommand*{\\imprCita}{${CITA}}
\\newcommand*{\\imprDOI}{${DOI}}
\\newcommand*{\\imprISBN}{${ISBN:-}}
\\newcommand*{\\imprCopyright}{${COPYRIGHT:-}}
\\newcommand*{\\imprLicenciaExtra}{${LIC}}
EOF
  cat "$IMPRENTA/portadilla.tex"
  case "$LIBRO" in
    muerte)
      printf '\\thispagestyle{empty}\\vspace*{\\fill}\\begin{center}\n'
      grep -v '^:::' contenido/dedicatoria.md | pandoc -t latex
      printf '\\end{center}\\vspace*{\\fill}\\vspace*{\\fill}\\clearpage\n' ;;
    agencydomains)   # la misma dedicatoria del PDF en línea
      awk '/^% --- Dedicatoria/{f=1} f' _build/frontmatter.tex ;;
  esac; } > "$PRE"
sed 's/\\chapter\*{\\rlap{\(.*\)}}/\\chapter*{\1}/' "$IMPRENTA/fdl-1.3.tex" > "$TMP/fdl.tex"
grep -qF '\chapter*{GNU Free Documentation License}' "$TMP/fdl.tex"
sed "s|@FDL@|$TMP/fdl.tex|" "$IMPRENTA/apendice-fdl.tex" > "$POST"

# --- Compilación -------------------------------------------------------------
EXTERIOR=0.6; SUPERIOR=0.55; INFERIOR=0.55   # ≥ 0,5" (Lulu) más holgura
interior_lulu() {   # margen interior total recomendado [G p. 9]
  local p=$1
  if   [ "$p" -le 60 ];  then echo 0.5
  elif [ "$p" -le 150 ]; then echo 0.625
  elif [ "$p" -le 400 ]; then echo 1
  elif [ "$p" -le 600 ]; then echo 1.125
  else                        echo 1.25; fi
}
compilar() {   # $1 = margen interior en pulgadas
  pandoc "$CUERPO" -f "$FORMATO" -t latex -s -o "$TMP/libro.tex" \
    -H "$SRC/agencydomains/_build/header-libro-extra.tex" \
    -H "$IMPRENTA/header-imprenta.tex" ${EXTRA[@]+"${EXTRA[@]}"} -B "$PRE" -A "$POST" \
    --lua-filter="$IMPRENTA/imprenta.lua" \
    -M caja-pt="$(echo "(6 - $1 - $EXTERIOR) * 72.27" | bc -l)" -M caja-apaisada-pt=530 \
    -V title-meta="$TITULO" -V author-meta="$AUTOR" \
    --toc --toc-depth="$TOCDEPTH" \
    -V documentclass=book -V classoption=twoside -V classoption=openright \
    -V geometry:paperwidth=6in -V geometry:paperheight=9in \
    -V geometry:inner="${1}in" -V geometry:outer="${EXTERIOR}in" \
    -V geometry:top="${SUPERIOR}in" -V geometry:bottom="${INFERIOR}in" \
    -V geometry:includeheadfoot -V geometry:footskip=22pt \
    -V mainfont="STIX Two Text" -V mathfont="STIX Two Math" \
    -V monofont="Source Code Pro" -V monofontoptions:Scale=0.85 \
    -V fontsize=11pt -V lang=es
  for i in 1 2 3; do
    ( cd "$TMP" && xelatex -interaction=nonstopmode -halt-on-error libro.tex > salida.txt ) \
      || { grep -A8 '^!' "$TMP/libro.log" >&2; exit 1; }
  done
  cp "$TMP/libro.pdf" "$PDF"; cp "$TMP/libro.log" "${PDF%.pdf}.log"
}
MIN=0.625
for intento in 1 2 3 4; do
  compilar "$MIN"
  P=$(pdfinfo "$PDF" | awk '/^Pages:/{print $2}')
  NUEVO=$(interior_lulu "$P")
  echo "  pasada $intento: interior ${MIN}\" → $P páginas (Lulu recomienda ${NUEVO}\")"
  [ "$NUEVO" = "$MIN" ] && break
  MIN=$NUEVO
done
[ "$(interior_lulu "$P")" = "$MIN" ] || { echo "✗ el margen interior no converge" >&2; exit 1; }

# --- Guardias ----------------------------------------------------------------
[ $((P % 2)) = 0 ] || { echo "✗ número impar de páginas: $P" >&2; exit 1; }
pdfinfo "$PDF" | grep -qE '^Page size: +432 x 648 pts' || { echo "✗ la página no mide 6×9" >&2; exit 1; }
SIN=$(pdffonts "$PDF" | tail -n +3 | awk '$(NF-4)!="yes"' | wc -l)
[ "$SIN" = 0 ] || { echo "✗ $SIN fuentes sin incrustar" >&2; exit 1; }
python3 "$IMPRENTA/margenes.py" "$PDF" "$MIN" "$EXTERIOR"
echo "✓ $PDF"
printf '  %s páginas · 6×9" · interior %s" · fuentes incrustadas\n' "$P" "$MIN"
LOMO=$(echo "$P / 444 + 0.06" | bc -l)
printf '  lomo (Lulu, rústica): %.3f" = %.2f mm\n' "$LOMO" "$(echo "$LOMO * 25.4" | bc -l)"
echo "  desbordes de caja > 1 pt en el log: $(grep -E '^Overfull .hbox \(([1-9][0-9]*)\.' "${PDF%.pdf}.log" | wc -l) · glifos ausentes: $(grep -c 'Missing character' "${PDF%.pdf}.log" || true)"
[ -n "${ISBN:-}" ] || echo "  pendiente: ISBN (hueco marcado en los créditos)"
[ -n "${COPYRIGHT:-}" ] || echo "  pendiente: COPYRIGHT (hueco marcado en los créditos)"

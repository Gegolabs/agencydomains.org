#!/bin/bash
# Construye la edición inglesa de The Real-Time Organization (the film + the commentary).
# Mismo diseño que la edición ES (build-pdf.sh): oneside, sin páginas en blanco.
set -euo pipefail
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
LIBRO_DIR="$( dirname "$SCRIPT_DIR" )"
cd "$LIBRO_DIR"
bash "$SCRIPT_DIR/concat.sh" "manifest-en.txt" "-EN"
VERSION=$(grep -m1 -oE "^## v[0-9]+\.[0-9]+(\.[0-9]+)?" CHANGELOG.md | cut -d" " -f2)
# concat.sh (compartido con la edición ES) emite siempre con base «OrganizacionTiempoReal».
MD="_dist/OrganizacionTiempoReal-EN-${VERSION}.md"
PDF="_dist/RealTimeOrganization-EN-${VERSION}.pdf"
HEADER="$LIBRO_DIR/../agencydomains/_build/header-libro-extra.tex"
# Portada (página 1) desde la maqueta de la trilogía; la página de título de
# pandoc queda detrás como portadilla. Ver ../trilogia/portada/render.sh.
PORTADA="_dist/portada-en.pdf"
bash "$LIBRO_DIR/../trilogia/portada/render.sh" rte en "$PORTADA"
TMPSRC="$(mktemp -t rte-pdf-en-XXXXXX).md"
TMPHDR="$(mktemp -t rte-hdr-en-XXXXXX).tex"
trap 'rm -f "$TMPSRC" "$TMPHDR"' EXIT
# Título de la caja del teaser en inglés (redefine el default ES de header-fusion.tex).
printf '\\renewcommand{\\cajateasertitulo}{What you just saw}\n' > "$TMPHDR"
# Del frontmatter solo sobrevive «The Trilogy» (promovida a página propia);
# el resto vive en la portada. Luego el libro desde el Prologue.
{ awk '/^## The Trilogy/{f=1} /^# Prologue/{f=0} f' "$MD" | sed '1s/^## /# /'
  sed -n '/^# Prologue/,$p' "$MD"; } > "$TMPSRC"
sed -i '' 's|](figuras/|](figuras-en/|g' "$TMPSRC" 2>/dev/null || sed -i 's|](figuras/|](figuras-en/|g' "$TMPSRC"
# Teasers de escena → caja cajateaser (ver build-pdf.sh para el detalle).
perl -0777 -i -pe 's{^> \*\*What you just saw:\*\*\n>\n> ([^\n]*)\n>\n> \*(The commentary for this scene: [^\n]*?)\.?\*\n}{::: {.cajateaser comentario="$2"}\n$1\n:::\n}gm' "$TMPSRC"
pandoc "$TMPSRC" -o "$PDF" \
  --pdf-engine=xelatex -H "$HEADER" -H "$SCRIPT_DIR/header-fusion.tex" -H "$TMPHDR" -H "${PORTADA%.pdf}.tex" \
  --lua-filter="$SCRIPT_DIR/teaser.lua" \
  --metadata title="The Real-Time Organization" --metadata subtitle="Agentive World" \
  --metadata author="César Obach-Renner" \
  --metadata date="Second edition ${VERSION} · December 2026" \
  --toc --toc-depth=1 \
  -V documentclass=book -V classoption=oneside -V geometry:margin=2.5cm \
  -V mainfont="STIX Two Text" -V mathfont="STIX Two Math" \
  -V monofont="Source Code Pro" -V monofontoptions:Scale=0.85 \
  -V fontsize=11pt -V lang=en --highlight-style=tango
echo "✓ $PDF"

# Libro-web inglés (servido como default en /real-time-organization/)
WEBBUILD="$LIBRO_DIR/../agencydomains/_build/web-build.py"
OUT="${1:-_dist/web-en}"
echo "→ libro-web (--lang en)…"
python3 "$WEBBUILD" \
  --md "$MD" --figuras "$LIBRO_DIR/figuras-en" \
  --agents "$LIBRO_DIR/para-agents.md" --pdf "$PDF" \
  --name RealTimeOrganization --title "The Real-Time Organization" --lang en --base /real-time-organization --out "$OUT" --version "$VERSION"
# La portada del PDF (página 1) se guarda también como portada.png del libro-web:
# la usa la tarjeta del libro en la portada del sitio.
if [ -n "${PDF:-}" ] && [ -f "$PDF" ]; then pdftoppm -png -r 60 -f 1 -l 1 -singlefile "$PDF" "$OUT/portada"; fi
echo "✓ edición inglesa The Real-Time Organization: MD + PDF + web en $OUT"

# La muerte del software como lo conocemos

### Libro I de la trilogía del Mundo Agentivo

**Autor:** César Obach-Renner · **Editor:** Soveria Press
**Edición:** Segunda edición · v2.0 · Diciembre 2026
**DOI:** [10.5281/zenodo.25523020](https://doi.org/10.5281/zenodo.25523020) (v2.0) · [10.5281/zenodo.23674805](https://doi.org/10.5281/zenodo.23674805) (concepto: apunta siempre a la última versión)
*(Slug técnico del libro: `muerte`.)*

¿Por qué ahora? El punto de partida de la trilogía: por qué deja de ser la forma
de automatizar un negocio describirlo una vez y congelarlo en un software, por qué
el software ahora es el agente, qué se pierde cuando cada organización construye
el suyo, y qué lo vuelve adoptable a escala: el sistema de la verdad.

## Fuentes

| Ruta | Qué es |
|---|---|
| `contenido/` | El libro en español (canónico) |
| `contenido-en/` | *The Death of Software as We Know It*, la edición en inglés (mismos archivos) |
| `para-agentes.md` · `para-agents.md` | Manifiestos canónicos para agentes (ES · EN) |
| `portada.html` · `portada-en.html` | La portada: el tomo I de la pila |
| `libro.css` · `notas-al-pie.lua` | Diseño del PDF (WeasyPrint) y notas al pie de página |
| `figuras/` | Las dos láminas ODA del TM Forum (Copyright © TM Forum 2024, fuera de la GFDL; no se modifican) |
| `_build/` | `build-pdf.sh` (ES) · `build-en.sh` (EN: PDF + web) · `build-web.sh` (ES web) |

## Publicación

- EN: <https://agencydomains.org/death-of-software/> · ES: <https://agencydomains.org/es/muerte-del-software/>
- Distribuibles: `DeathOfSoftware-vX.Y-en.pdf` · `MuerteDelSoftware-vX.Y-es.pdf` y
  sus manifiestos `-agents-{en,es}.{md,txt}` en la raíz de cada idioma.
- Tag de publicación: `muerte-vX.Y`, que debe coincidir con el primer `## vX.Y` de `CHANGELOG.md`.

A diferencia de los otros tres libros, el PDF no se arma con XeLaTeX sino con
WeasyPrint (`_build/libro.sh`), el mismo armado con que se depositan las versiones en
Zenodo. El PDF del sitio es el del registro con una diferencia: «Cómo citar» lleva
el DOI de su propia versión, que el PDF depositado no puede contener antes de existir.

## Licencia

GNU Free Documentation License v1.3. Las figuras 1 y 2 son del TM Forum (Copyright © TM Forum 2024. All Rights Reserved.) y quedan fuera de esta licencia: se reproducen con su permiso, en las condiciones que el libro transcribe en «TM Forum ODA Diagrams».

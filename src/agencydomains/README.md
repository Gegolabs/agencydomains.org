# AgencyDomains — fuente del libro

Fuente en **Markdown** del libro *AgencyDomains · Arquitectura Agentiva*.
Publicado en <https://agencydomains.org>. Licencia: **GNU FDL v1.3**.

**Autor:** César Obach-Renner · **Editor:** Soveria Press
**Edición:** Segunda edición · v2.0 · Diciembre 2026

## Estructura

- `contenido/` — el libro, un archivo por capítulo/sección (orden en `_build/manifest.txt`).
- `figuras/` — las 52 figuras del libro (PNG): g01 a g51 y g53; más g52, figura del shell del sitio.
- `para-agentes.md` — manifiesto canónico para agentes (español).
- `para-agents.md` — manifiesto canónico para agentes (inglés).
- `_build/` — scripts de construcción (Markdown único + PDF).

## Construir

Requiere `pandoc` y `xelatex` (MacTeX o equivalente) + fuentes STIX Two Text y Menlo.

```sh
bash _build/build-pdf.sh   # PDF + Markdown único + manifiesto de agentes (en _dist/)
bash _build/build-web.sh   # libro-web multipágina (una página por capítulo)
```

## Contribuir

Erratas y mejoras vía *pull request* sobre los archivos de `contenido/`.
Los artefactos de `_dist/` son **generados** — edita siempre la fuente.

---
Editado por **Soveria Press** · GNU FDL v1.3.

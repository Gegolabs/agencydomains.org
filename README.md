# agencydomains.org

Sitio y **fuente abierta** de la trilogía del **Mundo Agentivo** y su implementación de referencia.

Publicado en **https://agencydomains.org**: el workflow arma el sitio y lo sube a un bucket S3 privado que sirve CloudFront.

## Contenido

| Ruta | Qué es |
|---|---|
| `src/agencydomains/` | **Fuente canónica** del libro AgencyDomains (Markdown ES + EN, figuras, builds) — aquí llegan los *pull requests* |
| `src/agencydomains/editorial/` | Historia editorial pública del libro: auditorías y decisiones |
| `src/muerte/` | Fuente del Libro I, *La muerte del software como lo conocemos* (ES + EN, manifiestos, portada; PDF con WeasyPrint) |
| `src/rte/` | Fuente del Libro II, *La Organización en Tiempo Real* (ES + EN, manifiestos, figuras); `rte` es su slug técnico |
| `src/aura/` | Fuente del Libro III, *AURA* (ES + EN, sus seis especificaciones en `specs/`, manifiestos, figuras) |
| `src/trilogia/` | Lo común a los cuatro libros: portadas, cabeceras y armado del manifiesto unificado para agentes |
| `src/_fonts/` | Tipografías del PDF (STIX Two · Source Code Pro), vendorizadas bajo SIL OFL |
| `site/` | Shell estático del sitio: landings EN/ES, `llms.txt`, assets, y la escalera de entrada `/invitation/` y `/10-minutes/` (con sus pares `/es/invitacion/` y `/es/10-minutos/`); los cuatro libros se publican en `/death-of-software/` · `/real-time-organization/` · `/aura/` · `/agencydomains/` (ES bajo `/es/`) |
| `.github/workflows/publish.yml` | El **publicador**: un tag `muerte-vX.Y`, `rte-vX.Y`, `aura-vX.Y` o `agencydomains-vX.Y` construye todo (web ES/EN, PDFs, manifiestos para agentes) y lo publica; cada tag publica toda la rama `main` |

Lo publicado (el libro navegable, los PDFs, los manifiestos `AgencyDomains-vX.Y-agents-{en,es}.{md,txt}`)
**no vive en el repo**: lo construye y despliega el workflow en cada tag.

## Contribuir

Los libros se publican bajo **GNU Free Documentation License v1.3**. Su fuente Markdown vive en
`src/`. Para corregir una errata o proponer una mejora, abre un *pull request* sobre el archivo
correspondiente en `src/agencydomains/contenido/` (español, fuente primaria) o `src/agencydomains/contenido-en/` (inglés).

La **implementación de referencia (Vergis)** vive en su propio repositorio, bajo **AGPL-3.0**:
[github.com/gegolabs/vergis](https://github.com/gegolabs/vergis).

## Licencias

- **Libros / documentación:** GNU FDL v1.3 — ver `LICENSE`.
- **Vergis (código):** AGPL-3.0 — en su repositorio.

---
Editado por **Soveria Press**.

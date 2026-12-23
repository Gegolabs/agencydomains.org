# Medición de las figuras en los interiores de imprenta

Interiores 6×9 pulgadas, edición ES v2.0. Criterio: rótulo menor de al menos 6 puntos
impresos (ideal, 7) y resolución de al menos 300 ppp al tamaño impreso.

**Cómo se midió.** Página, ancho y ppp salen de `pdfimages -list` sobre el PDF («ancho» es
el lado horizontal de la lámina, aunque vaya girada). El rótulo menor sale del HTML de cada
figura, abierto en Chromium: el cuerpo de letra más chico de los textos visibles, llevado a
puntos con los ppp impresos. En las dos láminas © TM Forum no hay fuente, solo el PNG: su
rótulo está estimado a ojo sobre los píxeles (≈). «Antes» es la versión que usaba las láminas
de pantalla; «ahora», la que usa las variantes de `figuras-imprenta/`.

Las variantes se rehacen con `python3 src/_imprenta/figuras-render.py <libro>`; ese render
comprueba el cuerpo mínimo, los desbordes, los solapes y que las palabras sean las mismas que
en la figura de pantalla. `g01-lamina-indice` y `g52-transito-dos-mundos` también tienen
variante, pero no están en la tabla porque el interior del Libro IV no las imprime.

## Libro I · La muerte del software

| Fig. | Lámina | Pág. | Ancho antes | ppp antes | Rótulo antes | Pág. | Ancho ahora | ppp ahora | Rótulo ahora | Qué se hizo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `oda-functional-architecture-r24` | 57 | 4,77" | 496 | ≈ 4,8 pt | 58 | 7,15" | 331 | ≈ 7,2 pt | girada |
| 2 | `oda-component-inventory-r24` | 58 | 7,14" | 266 | ≈ 4,5 pt | 59 | 7,14" | 266 | ≈ 4,5 pt | sin cambio: girada; no cumple |

## Libro II · La Organización en Tiempo Real

| Fig. | Lámina | Pág. | Ancho antes | ppp antes | Rótulo antes | Pág. | Ancho ahora | ppp ahora | Rótulo ahora | Qué se hizo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `f01-tres-estadios` | 50 | 4,78" | 307 | 2,8 pt | 50 | 4,76" | 600 | 7,2 pt | rehecha |
| 2 | `f02-fabricas-absorbedores` | 52 | 4,78" | 307 | 2,8 pt | 53 | 4,76" | 600 | 7,2 pt | rehecha |
| 3 | `f03-siete-mecanismos` | 55 | 4,78" | 307 | 2,6 pt | 56 | 4,76" | 600 | 7,0 pt | rehecha |
| 4 | `f04-espectro-representacion` | 67 | 4,78" | 303 | 2,6 pt | 67 | 4,76" | 600 | 7,0 pt | rehecha |
| 5 | `f05-tres-liberaciones` | 90 | 4,78" | 307 | 2,6 pt | 90 | 4,76" | 600 | 7,0 pt | rehecha |
| 6 | `f06-mapa-de-marcos` | 91 | 4,78" | 307 | 2,6 pt | 91 | 4,76" | 600 | 7,0 pt | rehecha |

## Libro III · AURA

| Fig. | Lámina | Pág. | Ancho antes | ppp antes | Rótulo antes | Pág. | Ancho ahora | ppp ahora | Rótulo ahora | Qué se hizo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `a02-piramide-valor` | 16 | 4,40" | 325 | 3,0 pt | 16 | 4,39" | 600 | 7,5 pt | rehecha |
| 2 | `a01-camino-aura` | 26 | 4,40" | 334 | 2,2 pt | 27 | 4,39" | 600 | 7,0 pt | rehecha |
| 3 | `a03-ejes-saber-hacer` | 35 | 4,41" | 222 | 3,6 pt | 37 | 4,39" | 600 | 7,0 pt | rehecha |
| 4 | `a04-iris-mapa` | 37 | 6,14" | 239 | 2,9 pt | 39 | 4,39" | 600 | 7,0 pt | rehecha |
| 5 | `a05-motor-niveles` | 93 | 6,38" | 230 | 3,3 pt | 95 | 4,39" | 600 | 7,0 pt | rehecha |
| 6 | `a06-montana` | 169 | 6,02" | 266 | 2,3 pt | 171 | 4,39" | 600 | 6,1 pt | rehecha, parte 1 de 2 |
|  | `a06-montana-2` |  | | |  | 172 | 4,39" | 600 | 7,0 pt | rehecha, parte 2 de 2 |

## Libro IV · AgencyDomains

| Fig. | Lámina | Pág. | Ancho antes | ppp antes | Rótulo antes | Pág. | Ancho ahora | ppp ahora | Rótulo ahora | Qué se hizo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `g02-linea-nadella` | 17 | 4,28" | 343 | 2,5 pt | 17 | 4,26" | 600 | 7,0 pt | rehecha |
| 2 | `g03-pregunta-divisoria` | 21 | 4,28" | 309 | 3,3 pt | 21 | 4,26" | 600 | 7,8 pt | rehecha |
| 3 | `g04-seis-dimensiones` | 32 | 4,28" | 349 | 2,3 pt | 32 | 4,26" | 600 | 7,0 pt | rehecha |
| 4 | `g05-ciclos` | 36 | 4,28" | 343 | 2,3 pt | 37 | 4,26" | 600 | 7,0 pt | rehecha |
| 5 | `g06-empresa-linea-tiemporeal` | 40 | 4,28" | 343 | 2,7 pt | 41 | 4,26" | 600 | 7,5 pt | rehecha |
| 6 | `g07-transicion` | 46 | 4,28" | 343 | 2,5 pt | 48 | 4,26" | 600 | 7,2 pt | rehecha |
| 7 | `g08-bca-3capas` | 59 | 4,28" | 343 | 2,3 pt | 61 | 4,26" | 600 | 7,0 pt | rehecha |
| 8 | `g09-bca-mapa-comparativo` | 66 | 6,14" | 239 | 3,0 pt | 69 | 4,26" | 600 | 7,0 pt | rehecha, parte 1 de 2 |
|  | `g09-bca-mapa-comparativo-2` |  | | |  | 70 | 4,26" | 600 | 7,5 pt | rehecha, parte 2 de 2 |
| 9 | `g10-cuatro-capas` | 85 | 4,27" | 330 | 2,2 pt | 88 | 4,26" | 600 | 7,0 pt | rehecha |
| 10 | `g11-tres-tiempos` | 89 | 4,27" | 330 | 2,4 pt | 92 | 4,26" | 600 | 7,0 pt | rehecha |
| 11 | `g12-composicion-capa1` | 95 | 4,27" | 330 | 2,2 pt | 99 | 4,26" | 600 | 7,0 pt | rehecha |
| 12 | `g14-faceta-vs-botlet` | 97 | 4,27" | 330 | 2,2 pt | 102 | 4,26" | 600 | 7,0 pt | rehecha |
| 13 | `g15-tres-fases` | 109 | 4,28" | 343 | 2,1 pt | 114 | 4,26" | 600 | 7,0 pt | rehecha |
| 14 | `g16-space-domain` | 111 | 4,28" | 343 | 2,3 pt | 116 | 4,26" | 600 | 7,0 pt | rehecha |
| 15 | `g17-anatomia-agencydomain` | 121 | 5,85" | 251 | 2,9 pt | 126 | 4,26" | 600 | 7,0 pt | rehecha |
| 16 | `g18-tres-regimenes` | 122 | 4,28" | 343 | 2,1 pt | 128 | 4,26" | 600 | 7,0 pt | rehecha |
| 17 | `g19-interfaz-capa2-capa3-mcp` | 128 | 7,15" | 201 | 3,6 pt | 135 | 4,26" | 600 | 6,5 pt | rehecha |
| 18 | `g20-federacion-vs-cluster` | 131 | 6,14" | 239 | 2,7 pt | 137 | 4,26" | 600 | 7,0 pt | rehecha |
| 19 | `g21-capa3-distribuida` | 132 | 4,27" | 330 | 2,2 pt | 139 | 4,26" | 600 | 7,0 pt | rehecha |
| 20 | `g22-ciclo-95-4-1` | 143 | 4,28" | 343 | 2,7 pt | 150 | 4,26" | 600 | 7,5 pt | rehecha |
| 21 | `g23-madurez-botlet` | 144 | 4,27" | 330 | 2,2 pt | 153 | 4,26" | 600 | 7,0 pt | rehecha |
| 22 | `g24-proto-botlet` | 150 | 5,87" | 245 | 2,9 pt | 159 | 4,26" | 600 | 7,0 pt | rehecha |
| 23 | `g51-generaciones-botlet` | 152 | 4,28" | 336 | 2,4 pt | 161 | 4,26" | 600 | 7,0 pt | rehecha |
| 24 | `g25-manifestacion-temporalidad` | 159 | 4,28" | 343 | 2,2 pt | 168 | 4,26" | 600 | 7,0 pt | rehecha |
| 25 | `g13-pi-multivista-drillthrough` | 161 | 4,28" | 336 | 2,1 pt | 171 | 4,26" | 600 | 7,0 pt | rehecha |
| 26 | `g26-neurobiologia` | 169 | 4,28" | 343 | 2,3 pt | 180 | 4,26" | 600 | 7,0 pt | rehecha |
| 27 | `g27-tokens-suscripcion` | 171 | 4,28" | 343 | 2,1 pt | 182 | 4,26" | 600 | 7,0 pt | rehecha |
| 28 | `g28-tres-entregables` | 178 | 4,28" | 343 | 2,2 pt | 189 | 4,26" | 600 | 7,0 pt | rehecha |
| 29 | `g29-arbol-capabilities` | 181 | 4,28" | 343 | 2,1 pt | 193 | 4,26" | 600 | 7,0 pt | rehecha |
| 30 | `g30-cinco-pilares` | 201 | 4,28" | 260 | 3,6 pt | 214 | 4,26" | 600 | 7,5 pt | rehecha |
| 31 | `g31-pilares-x-capas` | 212 | 4,28" | 343 | 2,3 pt | 227 | 4,26" | 600 | 7,0 pt | rehecha |
| 32 | `g32-asistente-vs-agente` | 216 | 4,28" | 343 | 2,1 pt | 231 | 4,26" | 600 | 7,0 pt | rehecha |
| 33 | `g14-faceta-vs-botlet` | 227 | 4,27" | 330 | 2,2 pt | 242 | 4,26" | 600 | 7,0 pt | rehecha |
| 34 | `g53-cadena-atribuciones` | 252 | 4,28" | 343 | 3,1 pt | 268 | 4,26" | 600 | 7,4 pt | rehecha |
| 35 | `g33-once-eslabones` | 264 | 7,16" | 205 | 3,2 pt | 280 | 4,26" | 600 | 7,0 pt | rehecha |
| 36 | `g34-cobertura-profundidad` | 269 | 6,14" | 239 | 2,7 pt | 285 | 4,26" | 600 | 7,0 pt | rehecha |
| 37 | `g35-cuatro-arquetipos` | 270 | 4,28" | 343 | 2,1 pt | 286 | 4,26" | 600 | 7,0 pt | rehecha |
| 38 | `g36-trayectoria-gigantes` | 277 | 6,14" | 239 | 3,0 pt | 293 | 4,26" | 600 | 7,0 pt | rehecha |
| 39 | `g37-gateway` | 278 | 4,28" | 343 | 2,3 pt | 294 | 4,26" | 600 | 7,0 pt | rehecha |
| 40 | `g38-discoverability` | 282 | 4,28" | 343 | 2,3 pt | 299 | 4,26" | 600 | 7,0 pt | rehecha |
| 41 | `g39-mundo-carbono` | 295 | 4,28" | 343 | 2,1 pt | 312 | 4,26" | 600 | 7,0 pt | rehecha |
| 42 | `g40-antes-despues` | 306 | 4,28" | 343 | 2,1 pt | 324 | 4,26" | 600 | 7,0 pt | rehecha |
| 43 | `g41-kimball-barnizada` | 308 | 4,28" | 343 | 2,1 pt | 327 | 4,26" | 600 | 7,0 pt | rehecha |
| 44 | `g42-hyperscalers` | 310 | 4,28" | 343 | 2,1 pt | 330 | 4,26" | 600 | 6,5 pt | rehecha |
| 45 | `g43-jerarquia-politicas` | 316 | 4,28" | 343 | 2,1 pt | 336 | 4,26" | 600 | 7,0 pt | rehecha |
| 46 | `g44-crudlex-matriz` | 321 | 4,28" | 343 | 2,1 pt | 342 | 4,26" | 600 | 6,6 pt | rehecha |
| 47 | `g45-venn-crudlex` | 322 | 4,28" | 334 | 2,4 pt | 344 | 4,26" | 600 | 7,5 pt | rehecha |
| 48 | `g46-cadena-log` | 324 | 4,28" | 343 | 2,1 pt | 346 | 4,26" | 600 | 7,0 pt | rehecha |
| 49 | `g47-flujo-aprobacion` | 327 | 4,28" | 343 | 2,3 pt | 350 | 4,26" | 600 | 7,0 pt | rehecha |
| 50 | `g48-tripartito` | 333 | 4,28" | 343 | 2,3 pt | 357 | 4,26" | 600 | 7,0 pt | rehecha |
| 51 | `g49-vergis-botler-mira` | 344 | 7,16" | 197 | 3,7 pt | 368 | 4,26" | 600 | 7,0 pt | rehecha |
| 52 | `g50-fronteras` | 355 | 4,28" | 343 | 2,1 pt | 379 | 4,26" | 600 | 7,0 pt | rehecha |

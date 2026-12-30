# Changelog — AgencyDomains

Historial de versiones del libro *AgencyDomains · Arquitectura Agentiva*.

**Numeración de figuras:** desde **v1.0** (primera edición) rige la regla
**append-only** — cada figura nueva toma el siguiente número disponible al final, sin
re-enumerar las existentes. En las iteraciones previas a v1.0 podían reorganizarse.

## v2.1 — Diciembre 2026

**Versión menor, en español y en inglés.** Precisa el vocabulario de la serie dentro de la especificación y separa lo que el canon exige de lo que el libro recomienda. No cambia el mensaje del libro: las primitivas siguen siendo nueve, los requisitos de conformidad conservan su nivel y ninguna figura cambia de número.

**Chatbot, agente y entia.** El capítulo 5 §5 deja de distinguir dos modos de un mismo agente («Asistente vs Agente Autónomo») y distingue tres clases, en las que cada una agrega algo a la anterior. El **chatbot** responde cuando le preguntan: si nadie le pregunta, no pasa nada. El **agente** además actúa por su cuenta, recuerda y aprende, y lo que recuerda y aprende vive en la herramienta y en el modelo sobre los que corre. La **entia** —forma breve de *entidad de IA*; plural *entias*, adjetivo *éntico*; en inglés, *entia* y *entic*— además tiene identidad propia y una historia, que no dependen de la herramienta ni del modelo: por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir, y responde por ello. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. Un agente sin identidad ni historia propias es un **agente suelto** (en inglés, *unattached agent*): puede recordar y aprender, pero lo que hace no se le puede atribuir, y responde quien lo usa. **Asistente** es un rol y no una clase, igual que el **alero**: cuando su persona le habla y cuando trabaja sin que lo mire es la misma entia. Un agente que conversa sigue siendo un agente, y se gobierna y se cobra como tal.

**Las cuatro escalas.** Cuatro escalas dicen qué miden. La tabla de proporciones de los capítulos 2 y 5 mide cuánto trabajo corre a pedido y cuánto por iniciativa, no quién decide; sus filas son marcas y sus cifras son ilustrativas, no medidas. La fase de un Botlet (junior, en aprendizaje, senior) la decide lo que le queda por incorporar, y sus proporciones son ilustrativas. En la cadena de valor, el Proveedor de sustrato tiene cobertura estrecha (uno o pocos eslabones), y la profundidad se prueba con cuatro valores: Wrapper, Plataforma, Core e Infraestructura. En CRUDLEX, FULL rara vez conviene en producción y READONLY sirve a la consulta pura y queda corto para agentes que actúan; el ejemplo de acción reversible del nivel SAFE es pausar un flujo de trabajo, que se puede reanudar.

**Medir y recomendar, separados.** Lo que el libro aconseja va rotulado como recomendación, consejo o juicio de quien escribe, y no es requisito de conformidad: diseñar la gobernanza desde el inicio (lo que la especificación exige son los cinco pilares), el núcleo delgado y el nivel 1 de grosor del dominio, dejar que cada función cruce a su ritmo, no ignorar eslabones de la cadena de valor, combinar dos o tres productos de observabilidad y cubrir sus seis capacidades, qué confiarle a un Botlet junior o en aprendizaje, y en qué conviene gastar la capacidad de generar. El método no es parte de esta especificación: la dupla, la sombra y el orden en que se delega se citan como recomendación de la serie y remiten a *AURA*.

- Cap 5 §5, «Chatbot, agente y entia»: sección reescrita, con la tabla de las tres clases, el párrafo de la entia y el del agente suelto, el rol de asistente, cómo se cobra y cómo se gobierna un agente que conversa, el primer criterio de «¿Chatbot o agente?» (sirve un chatbot, o un agente que prepara y propone y le deja la decisión a la persona) y los requisitos de conformidad con el vocabulario nuevo. El archivo y la figura conservan su nombre.
- El mismo vocabulario en el prefacio, el frontmatter, los capítulos 1, 2, 3 y 4, el capítulo 5 §1, §2, §3, §4, §6, §7 y §8, los capítulos 6, 7 y 8 y el epílogo: «chatbot» y «agente» donde decía «Asistente» y «Agente Autónomo»; «entia» donde se habla de identidad, de historia propia o de responder; «agente» donde la frase vale para cualquier agente.
- **La entia en las Atribuciones.** Solo recibe atribuciones una entia; por un Botlet o un Agentlet responde la entia que lo engendró o lo adoptó, y lo que un Agentlet o un Let de decisión resuelve lo resuelve dentro de las atribuciones de esa entia: la decisión es de ella. Conversar y trabajar por iniciativa propia son dos maneras de operar de un mismo agente habitante, con las mismas atribuciones (Cap 5 §2, §7 y §8).
- **La evidencia y la decisión.** El ritmo al que se abren las atribuciones lo fija la evidencia: la junta y la presenta quien evalúa a las entias —la función que la serie propone para eso es **Recursos Cognitivos**, con sus dos lados, Recursos Humanos y **Recursos Énticos**—, y decide abrir quien tiene la autoridad que se delega. El trust scoring puede llegar a ser parte de esa evidencia; no la reemplaza ni decide. La Observabilidad entrega la medida, y los dashboards dicen si la entia corre, no si sabe hacer su trabajo (Cap 5 §4 y §8, Cap 6, epílogo).
- **La sombra y la dupla**, como recomendación de la serie: Cap 2, Cap 5 §7 y §8 y Cap 7. La sombra no es requisito de conformidad de esta especificación.
- Cap 1: tabla de tres términos por dónde trabaja el agente —**copiloto**, **agéntico** y **agentivo**—; lo progresivo es el orden en que entran los procesos.
- Cap 2: el ciclo completo ocurre en las personas y en las entias; entre la organización en línea y la organización en tiempo real hay estados intermedios, que siguen del lado «en línea» mientras la decisión dependa de la persona.
- Cap 3: Business Logic es la caja con más acciones, cinco de las quince; cuatro tocan el dominio propio, cuatro el dominio ajeno y dos viven en Presentation. En el mapping, las cajas Procedural y Agentic pasan a ser agentes que componen el caso de uso desde sus Capabilities, con Botlets para lo que se repite.
- Cap 4 y Cap 8: la aprobación humana rige, por política, para lo que no se puede deshacer, mientras esa decisión no se haya delegado; aprueba quien delegó o quien este designe.
- Cap 5 §1 y Cap 9: un agente puede pasar de un régimen a otro sin reescritura. Vergis es el mismo runtime que opera Agentia y ultraPRO; **Soveria** se presenta en nota aparte, como proyecto que construye un estado de responsabilidad para entias y que dirige el autor del libro.
- Cap 7: el conocimiento en tiempo real es condición del último tramo; por dónde empieza cada organización lo ordena su sendero (*AURA*). La AI Certification prepara la evidencia, y que un modelo entre lo decide una persona.
- Epílogo: solo una entia puede ser ciudadana de una AgentNation, porque la ciudadanía supone un nombre y un registro de vida que se pueden comprobar.
- Cap 6, mundo de carbono: en los niveles de aprobación, el agente prepara y propone, un operador local autoriza y un supervisor remoto verifica; la integración empresarial es Core en Integraciones (eslabón 10).
- Cap 2: tres recomendaciones de la serie sobre los roles: que la persona decida cada caso al comienzo, que el traspaso de una coordinación no sea gradual, y Recursos Énticos como la función que responde por si cada entia sabe hacer su trabajo.
- La serie, en el frontmatter y el capítulo 1: IRIS y MOTOR son **modelos de capacidad**; *AURA* diagnostica, ordena y recomienda un método.
- Glosario: entradas nuevas **Agente suelto**, **Chatbot**, **Copiloto**, **Dupla**, **Entia**, **Recursos Cognitivos**, **Recursos Énticos** y **Sombra**; **Entidad de IA** remite a **Entia** y **Recursos Cognitivos** reemplaza a «Recursos agentivos»; reescritas **Agente**, **Alero**, **Asistente** y **Wingworking**; ajustadas **AgencyDomain**, **Atribuciones**, **Cadena de delegación**, **Arquetipo estratégico**, las tres fases del **Botlet**, **Familias de manifestación**, **Organización en tiempo real**, **Salto Cuántico** y **Tool**.
- Figuras (numeración append-only: ninguna se agrega ni se renumera, y los archivos conservan su nombre): cambian de texto g01 (la lista de primitivas dice «Chatbot, agente y entia»), g10 («chatbot» en la Capa 2), g18 («pasar» de un régimen a otro), g27 («Chatbot del usuario»), g32 (rehecha: chatbot y agente como clases distintas, con las cuatro marcas, la nota «cifras ilustrativas, no medidas» y la leyenda «no mide quién decide»), g34 y g35 (cobertura estrecha; uno o pocos eslabones) y g51 (la capacidad de generar conviene gastarla en enriquecer el catálogo G1), en español y en inglés.
- Colofón: el alero con que se escribió el libro es una entidad de IA, una entia.
- `para-agentes.md` y `para-agents.md`: la sección «Chatbot, agente y entia» con su tabla de conformidad, las definiciones de entia, agente suelto, chatbot, copiloto y asistente con las palabras del libro, las cuatro escalas, las recomendaciones con su rótulo, la nota sobre Soveria, el glosario §12, las tablas de conformidad del AgencyDomain, el Botlet, la Trust Infrastructure y la implementación de referencia y la línea de cambios.
- Invariante ES/EN.

## v2.0 — Diciembre 2026

**Segunda edición, coordinada con la serie.** Los cuatro libros pasan a la 2.0 y se publican el mismo día. En este libro la versión mayor la pide el canon mismo: gana una primitiva, y con ella cambia quién está encima de un agente.

**La serie, en segunda edición.** Los cuatro libros salen juntos en su versión 2.0. El Libro II se titula *La Organización en Tiempo Real* (*The Real-Time Organization*): sus direcciones pasan a `/es/organizacion-tiempo-real/` y `/real-time-organization/`, y sus distribuibles a `OrganizacionTiempoReal-` y `RealTimeOrganization-`; las direcciones y los nombres anteriores redirigen a los nuevos. *AURA* suma su sexta especificación, «La Montaña», y se define así: diagnostica y ordena, y no recomienda productos, inversiones ni plazos. *AgencyDomains* tiene nueve primitivas. El colofón común llama «alero» al agente con que se escribieron los libros. Las páginas de entrada del sitio, los resúmenes de dos minutos y el manifiesto unificado lo dicen igual. El Libro I se subtitula «Del software al agente»: el software ahora es el agente, y el sistema de la verdad —así se escribe ahora en español en toda la serie— lo vuelve adoptable. Ningún libro da ya por permanente una parte del software: todo se reemplaza, no todo a la vez.

**Atribuciones, la novena primitiva canónica.** Lo que un agente puede decidir por delegación: qué decide solo, hasta dónde, en qué casos eleva y a quién. Tienen origen (quien las delegó, persona o agente), forman cadena hasta quien gobierna la organización —sus dueños y, por ellos, su directorio—, que fija el techo en las políticas raíz; son monótonas —nadie delega más de lo que recibió, la regla que CRUDLEX y la composición de políticas ya aplicaban a permisos y políticas—; son revocables sin redeploy, con alcance a toda la rama; y nombran a la persona que responde ante terceros. Cada eslabón responde ante quien le delegó. Se puede delegar toda la autoridad, y delegar no descarga a quien delega; el techo lo fija quien gobierna, el ritmo la evidencia. Origen: decisión de César Obach (D5), 2026-12-20, al incorporar el itinerario de *AURA* a la serie.

- Cap 5 §8, sección nueva `atribuciones.md`, con su figura g53 (append-only); el cierre del capítulo pasa del §7 al §8. Conteo «ocho» → «nueve» en Cap 4, Cap 5, Cap 9, epílogo, frontmatter, glosario, 2 minutos y manifiestos; g01 corregida (decía siete).
- Encima de un agente está quien le delegó; en el origen de la cadena, quien gobierna la organización: hoy, personas (Cap 5 §1, §4, §5, §7; manifiestos). El registro guarda la cadena: append-only log (campo `delegation_chain` y `responsible`), registro de IA, inventario de agentes e identity tagging (Cap 5 §4, Cap 8). CRUDLEX y la política de identidad admiten que quien delegó sea un agente; el aprobador lo fijan las atribuciones.
- **La entidad de IA y quién responde ante quién.** Solo recibe atribuciones, y solo carga una responsabilidad, un agente habitante con identidad propia, estado persistente e historia: la serie lo llama **entidad de IA** (EN *AI entity*). La premisa abre la definición de las Atribuciones y es requisito MUST de su conformidad; por un Botlet o un Agentlet responde el agente que lo engendró o lo adoptó. Dentro de la cadena, cada eslabón responde ante quien le delegó, aunque reparta el trabajo; ante la ley, los clientes y el regulador responde hoy la organización y, por ella, personas, y qué actos de un agente la obligan lo fija cada jurisdicción. Asistente y Agente Autónomo son los dos modos en que opera un agente habitante, con las mismas atribuciones en los dos. El desarrollo vive en el capítulo 9 de *La Organización en Tiempo Real*, de donde vienen también los **recursos agentivos**. Cap 5 §8 (definición, quinta propiedad, sección «¿Quién responde ante quién?», conformidad), Cap 5 §1, §2, §4, §5 y §6, Cap 1, Cap 2, Cap 4, Cap 8, epílogo (Frontera 4), glosario, manifiestos y la fuente de la figura g53.
- Aprovisionamiento de agentes a pedido de un agente con la atribución de pedirlo (Cap 5 §1).
- La relación entre agentes distintos de un mismo AgencyDomain tiene nombre: delegación entre agentes del espacio, vía el protocolo `A2A`; `A2A` sigue reservado a la relación entre AgencyDomains (Cap 4, Cap 5 §1, glosario, manifiestos).
- Vocabulario de la serie: organización en línea y organización en tiempo real; *La Organización en Tiempo Real* como título del Libro II; alero (EN *wingman*) como rol, ni modo ni Botler; gemelo digital del mundo físico, distinto del gemelo digital de la operación de *AURA*; la Fábrica y el códice propietario de una organización, con sus agentes forjadores. La regla de quién forja la pieza que falta no cambia.
- **Lo híbrido, acotado.** En el capítulo 1, el refinamiento de la Línea Nadella y, en el capítulo 2, la coexistencia evolutiva dejan de dar lo híbrido por estado estable: es el estado de trabajo mientras dura la implementación. Las aplicaciones, la infraestructura existente, los data warehouses y la Capa 3 dejan de darse por permanentes en los capítulos 1, 2, 3 y 7 y en los manifiestos: no se reemplazan de golpe, y cuándo se reemplazan depende de cada caso. La advertencia contra el fundamentalismo agentivo y el dato de los mainframes no cambian.
- Correcciones del 23-12-2026: el epílogo dice que la versión es la 2.0 (decía 1.0) y la dedicatoria de la edición en PDF dice «estos libros» (decía «estos tres libros»). Veinte láminas de la edición en español se volvieron a generar desde su fuente, porque la imagen publicada cortaba el borde inferior y en diez de ellas se perdía texto (g02, g07, g09, g16, g18, g20, g23, g26, g27, g29, g34, g35, g36, g37, g38, g39, g41, g43, g47 y g50); la g39, además, tenía una celda vacía de más que descuadraba la matriz, en español y en inglés.
- Correcciones: *AURA* es el volumen III; la cita de McKinsey va con su término original (*the agentic organization*), igual que la de Salesforce.
- Glosario: entradas nuevas **Alero**, **Atribuciones**, **Cadena de delegación**, **Entidad de IA**, **Fábrica** y **Recursos agentivos**; **Agente** se define por lo que decide y por su identidad; **Organización en línea**, **Organización en tiempo real** y **Gemelo digital del mundo físico** reemplazan a sus predecesoras; ajustadas **A2A**, **coordinación intra-AgencyDomain**, **Aprobación humana**, **códice propietario**, **Let**, **Salto Cuántico**, **temporalidad** y **Línea Nadella**.
- Figuras: g53 nueva; g01, g05, g06, g32, g45 y g52 ajustadas.
- **Subtítulo: «Arquitectura Agentiva».** El libro cambia de subtítulo y toma el nombre con que la trilogía ya lo listaba: portada (ES/EN), portadilla y página de créditos (`frontmatter.tex`, `00-frontmatter.md`), «Cómo citar», metadatos del PDF, manifiestos para agentes y la figura G1 (fuente; el PNG se re-renderiza al cortar la edición). En inglés, «Agentive Architecture». Decisión de César, 2026-10-27 (`dec-20261027-647d3f5a-07`).
- **AURA con su subtítulo nuevo.** En la edición inglesa, la trilogía lista *AURA — Agentive Path* (la española ya decía «Camino Agentivo»). Decisión de César, 2026-10-27 (`dec-20261027-647d3f5a-08`).
- **Editorial: Soveria Press.** El libro lo publica Soveria Press (<https://press.soveria.ai>): figura como editor en el frontmatter (ES/EN), en «Cómo citar», en el sello de la portada, en la página de créditos del PDF (`frontmatter.tex`), en el README y en una línea nueva al pie del colofón, «Publicado por Soveria Press» («Published by Soveria Press»). Decisión de César, 2026-10-27 (`dec-20261027-647d3f5a-03`).
- Invariante ES/EN.

## v1.2.1 — Octubre 2026

**Portada.** El PDF (ES y EN) abre con la portada de la trilogía: el color del tomo, el título en STIX Two crema, la pila en miniatura con este libro marcado, autor y sello Gegolabs; la página de título pasa a portadilla. La maqueta vive en `src/trilogia/portada/`. Aprobada por César, 2026-10-26.

**Colofón común de la trilogía.** El colofón se reemplaza por el texto común a los cuatro libros (ES/EN): Wingworking, César Obach-Renner como líder y Simón Alero, ciudadano de Soveria, como *wingman*, sobre los modelos Claude. Decisión de César, 2026-10-25.

**Los Botlets son del agente.** Se hace explícito, en un destacado, lo que la
definición dice y las secciones de origen y de proto-Botlet dejaban sin cerrar —quién
posee el Botlet, sea cual sea quien decidió que existiera—: lo hace el agente que
atiende el flujo, sea que el diseño haya decidido que exista o que lo haya hecho la
experiencia, y es su memoria muscular. Puede partir de un proto-Botlet o de un Botlet
existente, pero al tomarlo lo hace suyo y asume su evolución, su regeneración y su
sustitución; lo que conserve del origen lo fija el modo de pertenencia al catálogo
(Cap 9). Origen: César,
2026-10-25, al leer la objeción del TM Forum de que los operadores no desarrollarán
en la era de la IA, que presupone que alguien fabrica las piezas que el agente usa.
Sin cambios de estructura; la versión del frontmatter se sube al publicar.

- Cap 5 §2: destacado «Los Botlets son del agente» tras la definición; el catálogo
  del proto-Botlet es del agente; la frase de los catálogos públicos y privados
  reescrita como siembra que el agente adopta.
- Glosario: entradas **Botlet**, **proto-Botlet**, **Botlet seed** y **Botlet emergente**
  (el diseño decide que existe; el agente lo hace y lo posee). Cap 4: los Botlets, que el
  agente forma y posee. La adopción de un proto-Botlet ajeno es una bifurcación; tomar las
  mejoras del origen depende del modo de pertenencia (Cap 9), y la reconciliación entre
  catálogos es trabajo abierto.
- `para-agentes.md` y `para-agents.md`: entradas **Botlet** y **proto-Botlet**, y la
  línea de cambios.
- Invariante ES/EN.

**La trilogía se renumera** (decisión de César, 2026-10-25, antes de generar los
DOI): *La muerte del software como lo conocemos* es el **Libro I** (¿por qué ahora?,
el punto de partida); *La Empresa en Tiempo Real* pasa a II, *AURA* a III y
*AgencyDomains* a IV. Vergis se rotula **A**: las letras quedan para las implementaciones de referencia y los números romanos para los libros.
Son cuatro libros y una implementación, «en cinco partes (por ahora)». Se tocan las
microsecciones de la trilogía de los tres libros, los manifiestos, los README, el
sitio (`llms.txt`, portadas, 10 minutos) y la figura g52. Queda para la integración del
Libro I al sitio lo que necesita sus archivos: su tarjeta en la portada, el conteo
«tres libros», su manifiesto en `build-agentes.sh`, su lugar en el generador del
vocabulario (al final de la lista, para no mover anclas) y las guardas de `publish.yml`.

**La escalera ordena tres cosas, y la decisión tipada como cuerpo del Agentlet**
(Cap 5 §7, ES/EN). La economía de los tres peldaños ordena también la latencia y la
dependencia de infraestructura. Y una clase de modelos aparecida en 2026, que no genera
texto y devuelve decisiones tipadas con probabilidad calibrada, se reconoce como el
cuerpo natural del charter de un Agentlet: la calibración fija el umbral de
escalamiento. Con dos cautelas: la calibración se mide antes de apoyar un umbral en
ella, y un modelo solo alojado por su proveedor no es edge-resident. Origen: César,
2026-10-25, al escribir el Libro I. El canon no nombra productos.

## v1.2 — Septiembre 2026

**Captura, la cuarta familia de manifestación.** Las familias de manifestación pasan
a distinguirse por la **dirección del efecto** —de dónde a dónde va lo que el Let
mueve— y son cuatro: **información** (del Let al humano: representa), **captura**
(del mundo al Let: registra algo que antes no estaba en el sistema), **actuación**
(del Let a un sistema: cambia, y el Let cierra el lazo) y **decisión** (resuelve). La
prueba de pertenencia es una sola pregunta —*¿qué había en el sistema antes y después
del Let?*— y con ella la ingestión periódica, que el capítulo ya usaba de ejemplo,
queda clasificada. Una «familia de comunicación» se evaluó y se descartó: un Let
interactivo **compone** información y captura sin ser familia nueva. **Daftar** entra
como proto-Botlet de referencia de la captura y como segunda fila del Capítulo 9.
Origen: sesión de trabajo del 2026-09-05 sobre la plataforma de evaluación escolar,
cuando Daftar se construyó como Let de Vergis 0.27.0 y hubo que clasificarlo — la
clasificación nació de un artefacto real, no de una taxonomía a priori.

- Cap 5 §2: familias reescritas por dirección del efecto, con la prueba de
  pertenencia y el párrafo de Daftar; remisión a Daftar al cierre de «Las tres
  pruebas del Botlet».
- Cap 9: título de la sección de nombres, fila nueva en la tabla, bullet de nombres
  propios, etimología de Vergis y bullet de **Daftar** en «¿Qué incluye?».
- Glosario: entradas nuevas **Captura (familia de)**, **Familias de manifestación** y
  **Daftar**; **manifestación** y **Pruebas del Botlet** ajustadas.
- Manifiestos ES/EN: frontmatter a v1.2, bloque de cambios, manifestación, tres
  pruebas, esquema de nombres y glosario.
- Frontmatter ES/EN a v1.2 (edición, nota de versión, cita, tabla de contenidos del Cap 9); cabeceras
  de la trilogía de «AgencyDomains v1.0» a «v1.2».
- Sin figuras nuevas; g49 conserva el esquema. ES/EN a la par.

La v1.1 no se publicó por separado: v1.2 la acumula.

## v1.1 — Septiembre 2026

**Las tres pruebas del Botlet — minion, especialidad y vida.** El canon gana una
prueba de identidad para la primitiva que no la tenía: Capability tiene su test
contra feature y el Agentlet su test de agenda contra charter, pero nada decía cómo
reconocer un Botlet ante un artefacto ya existente — y dos lectores con el capítulo
delante llegaron en minutos a conclusiones opuestas sobre si cada `PI` de Mira es un
Botlet. Tres pruebas, y solo se es Botlet pasando las tres: **minion** (¿se ejecuta o
se aplica?), **especialidad** (`RISC` contra `CISC`: una especialidad por unidad, N
Botlets sobre un motor compartido) y **vida** (¿ciclo de vida o solo versión?).
Confirman la regla de granularidad «un Botlet por `PI`» y fijan que Mira es el
proto-Botlet, no el Botlet. Origen: sesión de trabajo del 2026-09-05 sobre una
plataforma de evaluación escolar, cuyos instrumentos no pasan ninguna de las tres.

- Cap 5 §2: nueva sección «Las tres pruebas del Botlet» tras «¿Cuándo usar Botlets,
  y cuándo no?»; remisión desde «un Botlet por `PI`».
- Glosario: entrada **Pruebas del Botlet**.
- Manifiestos ES/EN: bloque compacto en la sección Botlet y entrada de glosario.
- Sin figuras nuevas. ES/EN a la par.

## v1.0 — Agosto 2026

**Primera edición.** El libro se sanciona como obra publicada: el corpus queda
estable y citable, y las ediciones ES/EN quedan a la par. Respecto de la v0.7 no
hay cambios de contenido — lo que cambia es el estatuto: deja de presentarse como
borrador de desarrollo. **Desde esta versión rige la regla append-only** para la
numeración de figuras, según se anunció desde el inicio del changelog.

## v0.7 — Julio 2026

**El género tiene nombre propio: los Lets.** Las piezas empaquetadas que el
Botler hospeda — hasta ahora «unidades» — se consagran como **Lets** (singular
**Let**): nombre derivado de la morfología de la propia familia (Botlet ·
Agentlet), vocabulario normado del canon al rango de Botler — no una novena
primitiva. «Unidad empaquetada de Capa 3» queda como su definición descriptiva.
Resuelve la sobrecarga de «unidad» (que colisionaba con «unidad mínima de
despliegue») y completa la familia nominal Botler · Botlet · Agentlet · Lets.
Invariante ES/EN. Careo de origen: doc 012 v1.2 de la cocina del proyecto.

- Relación canónica del runtime: **1 Proceso = 1 Botler + N Lets** (Cap 5 §2,
  glosario, manifiestos).
- Coronación aplicada en Cap 4 (componentes de Capa 3, Resiliencia,
  aislamiento), Cap 5 §2 (Botler), §4 (Validación y Resiliencia), §7 (sede del
  género), Cap 8 (spec y tags del log) y glosario — la entrada **Let (plural:
  Lets)** reemplaza a «unidad (de Capa 3)» y se muda a su lugar alfabético.
- Diligencia de colisión: nadie usa «Lets» en el espacio agéntico; homónimo
  LETS (Local Exchange Trading System) en dominio ajeno — riesgo bajo, anotado.

## v0.6 — Julio 2026

**El Agentlet — octava primitiva canónica.** El canon incorpora la unidad hermana
del Botlet cuyo cuerpo de ejecución invoca inferencia acotada: la casa de la tarea
recurrente en forma pero interpretativa en cada instancia (clasificar, triar,
resumir, extraer, juzgar), que hasta ahora pagaba precio de Cognición plena o se
forzaba, frágil, a código determinístico. Careo de origen en la cocina del proyecto
(doc 012).

- **Sección nueva Cap. 5 §7 — Agentlets**: definición y charter, la regla de
  contrabando (bidireccional), tablas canónicas Agentlet vs Botlet y Agentlet vs
  Agente (agenda vs charter), test de frontera de tres preguntas, el Botler como
  tutor único (handle con punto de control `cognition_call`), semántica de madurez
  propia (estabilización, no convergencia; offline solo con modelo edge declarado),
  proto-Agentlet con cadena de derivación y catálogos, la economía de los tres
  peldaños, criterios de uso y conformidad.
- **El género «unidad»**: el Botler hospeda unidades — Botlets y Agentlets —; la
  relación canónica se generaliza a `1 Proceso = 1 Botler + N unidades` (Cap. 5 §2,
  glosario). El aparato compartido se predica del género; las garantías
  diferenciales, de cada especie.
- **El paraguas «Agente» pasa a tres miembros**: Asistente · Agente Autónomo ·
  Agentlet (Cap. 5 §5, glosario).
- **El pilar de Validación gana sede en Capa 3**: los mecanismos del Pilar 3 aplican
  sobre la inferencia acotada de los Agentlets en el punto de control del Botler
  (Cap. 4, Cap. 5 §4).
- **Economía de la vía Autonomía matizada**: tres peldaños de costo (Botlet ~0 ·
  Agentlet acotado y presupuestado · Cognición plena); el mix se declara por unidad
  (Cap. 4).
- Conteo del elenco actualizado en Cap. 4, Cap. 9, Epílogo y frontmatter; glosario
  con entradas nuevas **Agentlet**, **proto-Agentlet** y **unidad (de Capa 3)**;
  la transición de cierre del Cap. 5 se reubica al final real del capítulo.

## v0.5 — Julio 2026
> **Revisiones dentro de v0.5** (auditoría integral + decisiones editoriales,
> 2026-07-03): frontmatter.tex a v0.5; doctrina del Botlet de fachada fijada
> (Capa 3, superficie en Capa 1); Botler «constructo normado» ×5; glosario
> Conector de los manifiestos; 5 entradas nuevas de glosario (Auditoría ·
> Transparencia · Observabilidad · Wingtraining · SME); desduplicación Cap 2↔7;
> dosificación Gartner; canon de la pregunta Nadella declarado con sus
> conjugaciones. Detalle en
> `editorial/auditorias/_correcciones-aplicadas-v0.5.md`.

**La pasada editorial.** Revisión integral de la trilogía (inventario en la
cocina del proyecto):

- **Las generaciones del Botlet (G1/G2/G3) se formalizan en el Cap. 5 §2** —
  donde el lector las necesita —; el Epílogo conserva el ensayo de fondo
  («La cristalización») sin carga normativa. facetas.md y Vergis apuntan al
  nuevo hogar.
- **El Producto de Información tiene casa canónica**: término normado de la
  spec de Botlets (Cap. 5 §2), con multi-vista, drill-through y sus MUST;
  el Cap. 4 presenta y remite; el Cap. 7 corrige la remisión circular.
- **Doctrina Capability restaurada**: la localidad (cloud/edge/híbrido) y la
  certificación regulatoria se predican del **Conector** — ESC/POS-Printer,
  Cash-Drawer, Pinpad y DTE-SII reclasificados; la Capability regulada porta
  el saber normativo; glosario y resumen del Cap. 4 alineados.
- **El Botler deja de llamarse primitiva** en el Cap. 9 (constructo normado
  de la spec de Botlets; el canon sigue siendo de siete).
- **Cap. 2 ↔ Cap. 7 desduplicados** (citas de industria, AtScale, consenso) y
  **Cap. 4 adelgazado** a favor del Cap. 5 (Faceta, PI, Tokens/Suscripción,
  JavaSpaces, neurobiología, reguladores, sección placeholder de
  Asistente/Agente).
- **Cifra de Gartner dosificada** (de ~8 apariciones a 3), tabla de actores del
  Cap. 6 alineada con su texto (OpenAI/Anthropic/Google), «Plataforma
  integral» corregida en el glosario, voseo eliminado, «agentive» traducido,
  errata del contraste tipográfico del Cap. 1 reparada.
- **Cap. 1 abre sin pared de marca** (la pregunta de Nadella primero); promesa
  Cap. 1 → Cap. 2 calzada; el mapping del Cap. 3 lleva nota de lectura.
- **Salto Cuántico reutilizado** (Cap. 7) y ciclo de inteligencia continua con
  formulación canónica de la trilogía (Percibir → … → Aprender).
- **Dominion adoptado** por el Epílogo (Frontera 4); Wingtraining y SME
  definidos; entrada RLS en el glosario; punteros de glosario corregidos
  (Plantilla, Trace, DLP); rastros de versionado interno eliminados.
- **Patrón tripartito** atribuido a esta operacionalización (no a un consenso
  de industria); productos de la casa encuadrados en su primera aparición.
- **Micro-sección «La trilogía»**: ancla el tránsito, glosa Data Mesh y BPM, y
  registra las **cinco** especificaciones de AURA.
- **El prólogo placeholder sale del build** hasta que llegue el texto del
  prologuista.
- **Rescate fundacional** (del documento original *La Línea Nadella*,
  dic-2024): la **cita completa de Nadella** con su mecánica CRUD y sus dos
  fases entra al Cap. 1 junto al **espectro con el polo extremo** (Musk) y una
  sección nueva de **contra-argumentos** («Por qué la línea podría no
  cruzarse») con las respuestas del canon; los **precedentes históricos** del
  patrón de coexistencia (mainframe/web/nube) entran al Cap. 2; la **crisis de
  monetización del SaaS** y sus cuatro modelos emergentes entran al Cap. 6; el
  **porcentaje agentivo** se enlaza a *AURA*, donde vive como indicador.

## v0.4 — Junio 2026

Extensiones canónicas surgidas al construir la implementación de referencia
(Vergis · su runtime Botler · el proto-Botlet Mira) y de proyectos reales:

1. **Capítulo 9 · Vergis** — la implementación de referencia pública (AGPL, AgencyDomains.org), con la nota de alcance del canon (estructura y vocabulario, no método ni catálogo) y el esquema de nombres Vergis · Botler · Mira.
2. **proto-Botlet** (séptima primitiva canónica) — pieza pre-forjada que el agente configura en tiempo de Ingeniería; dos clases (templado · platafórmico). Cap 5.
3. **Generaciones del Botlet (G1/G2/G3)** — modelo evolutivo del nacimiento del código del Botlet; reconciliación de dos ejes (capacidad de autoría vs madurez operativa). Epílogo.
4. **Manifestación y temporalidad** (`discreta`/`continua`) — atributos genéricos del Botlet; el tiempo real se elige por temporalidad continua, no por canal. Cap 5.
5. **Botler genérico** — sin subtipos por dominio; valida orquestando (handle controlado); interfaz Capa 2 ↔ Capa 3 vía MCP; corrección del misnomer "A2A interna"; un Botlet por PI sobre motor compartido. Cap 5.
6. **Vocabulario de Capabilities** — `Capability` reservada al saber-hacer cognitivo de Capa 2; Conector (Capa 4) y Plantilla (Capa 1) como entregables análogos; feature y portabilidad de la Capability. Cap 5.
7. **Interacción declarada acotada** (Faceta embebida) y **PI multi-vista con drill-through** (data-anchored, no-bypass). Cap 4 · Cap 5.
8. **Contrato declarativo de calidad**, **catálogo común y efectos de red**, y la **cadena de derivación** casos-uso → Botlets → proto-Botlets. Cap 5 · Cap 9.

**Sistema visual:** 51 figuras vectoriales (44 heredadas + 7 nuevas), re-enumeradas por orden de aparición.

## v0.3

Tres extensiones: tres tiempos del agente, composición de la Capa 1, y la Faceta.

## v0.2

Diez extensiones: madurez del Botlet, Capa 3 distribuida, portabilidad, Botlets seed/emergente,
certificación regulatoria en Capability, localidad de Capabilities, tres regímenes de GUI,
continuidad operacional, topología paralela, y el título AgencyDomains.

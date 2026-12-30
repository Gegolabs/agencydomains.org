---
título: Trilogía del Mundo Agentivo — Manifiesto unificado para agentes
composición: La muerte del software como lo conocemos @MUERTE_VERSION@ · La Organización en Tiempo Real @RTE_VERSION@ · AURA @AURA_VERSION@ · AgencyDomains @AGD_VERSION@ (los cuatro manifiestos canónicos, íntegros)
licencia: GNU FDL v1.3
audiencia: agentes que necesitan la trilogía completa en un solo documento
regla_de_precedencia: cada manifiesto es espejo de su libro humano; ante contradicción, gana el libro humano correspondiente
---

# Trilogía del Mundo Agentivo — Manifiesto unificado para agentes

> Este documento **ensambla, íntegros y sin editar**, los cuatro manifiestos canónicos para agentes de la Trilogía del Mundo Agentivo. Se genera automáticamente desde los manifiestos por libro — que son la fuente de verdad de cada libro y se versionan con su libro. Úsalo cuando necesites razonar sobre la trilogía completa; usa el manifiesto individual cuando trabajes dentro de un solo volumen.

## El tránsito (el marco que comparten los cuatro libros)

El tránsito que ocupa a la trilogía es uno solo: del mundo donde las personas abren aplicaciones para trabajar, al mundo donde los agentes de IA son la interfaz del trabajo. El método de la serie exige que esos agentes sean **entias**: entidades de IA, con identidad propia y con historia. La frontera es **la Línea Nadella** — *¿el humano abre aplicaciones para hacer su trabajo?*, en su formulación canónica; cada volumen la conjuga a su audiencia — y los cuatro volúmenes responden, en orden, las cuatro preguntas de ese tránsito:

| Vol | Libro | Pregunta | Rol | Audiencia |
|---|---|---|---|---|
| I | **La muerte del software como lo conocemos** | ¿Por qué ahora? | el punto de partida | Directorios y quienes deciden construir o comprar sistemas |
| II | **La Organización en Tiempo Real** — Mundo Agentivo | ¿Hacia dónde vamos? | el destino | Gerentes, directores y dueños de negocio, sin background técnico |
| III | **AURA** — Camino Agentivo | ¿Por dónde? | la ruta | Consultores y arquitectos de la transformación |
| IV | **AgencyDomains** — Arquitectura Agentiva | ¿Cómo llegamos? | el vehículo | Arquitectos e ingenieros que construyen o adoptan |

**Vergis** (no es un libro: es código) es la implementación de referencia, en <https://github.com/gegolabs/vergis>. La trilogía completa vive en <https://agencydomains.org>.

## Canon compartido (idéntico en los libros que lo usan, salvo conjugación declarada; el libro dueño desarrolla)

| Término | Definición de una línea | Libro dueño |
|---|---|---|
| **Línea Nadella** | La pregunta divisoria, en su formulación canónica: ¿el humano abre aplicaciones para hacer su trabajo? Sí → mundo agéntico; no → mundo agentivo. Conjugaciones oficiales por audiencia: «¿todavía abres aplicaciones para hacer tu trabajo?» (La Organización en Tiempo Real, segunda persona) · «¿sus empleados todavía abren aplicaciones para hacer su trabajo?» (AURA, voz del directivo) — las tres equivalentes | AgencyDomains (Cap 1); La Organización en Tiempo Real la presenta a nivel de visión |
| **agentivo / agéntico** | Agentivo = los agentes son la interfaz (transformación); agéntico = copilotos dentro de aplicaciones (evolución incremental). "Agéntico" nunca se usa en sentido positivo-tecnológico. *Éntico* es el adjetivo de *entia* («lo humano y lo éntico»). No es apócope de *agéntico* ni sinónimo de *agentivo* | AgencyDomains (Cap 1) · AURA (Introducción) |
| **Mundo Agentivo** (mayúsculas) | El paradigma como nombre propio; en minúsculas, adjetivo | AgencyDomains (convención tipográfica, Cap 1) |
| **organización en línea / organización en tiempo real** | La que accede a información al día pero depende de personas para actuar / la que detecta, interpreta, decide y actúa de forma continua y gobernada; plena cuando sus entias deciden y operan hasta donde se lo fijan quienes la gobiernan | AURA (Introducción, IRIS y La Montaña, la cumbre) · La Organización en Tiempo Real (el retrato del destino) · AgencyDomains (Cap 2) |
| **ciclo de inteligencia continua** | Percibir → Interpretar → Decidir → Actuar → Aprender — formulación canónica única en toda la trilogía | AURA (Introducción) |
| **Salto Cuántico** | El colapso del costo de la pregunta analítica (de semanas a segundos); frontera entre organización en línea y en tiempo real | AURA (Introducción; operacional como salto 4→5 de IRIS) · AgencyDomains (Cap 2) |
| **porcentaje agentivo** | Indicador de cruce: fracción de tareas delegables por completo a un agente sin abrir una aplicación (0-20 agéntico · 20-50 aproximación · 50-80 cruce · 80-100 agentivo; se mide por función) | AURA (Introducción) |
| **Trust Infrastructure** | Los cinco pilares (Gobernanza · Auditoría · Validación · Resiliencia · Transparencia) que separan pilotos de producción (no son los cinco pilares de La Montaña) | AgencyDomains (Cap 5 §4 y Cap 8); MOTOR la usa como umbral de madurez 1→2 |
| **coexistencia evolutiva / subsunción** | Cada etapa subsume a la anterior; el data warehouse no muere de golpe — se vuelve fuente que los agentes consumen, y también se reemplaza | AURA · AgencyDomains (Cap 2) |
| **las tres liberaciones** | De las herramientas (flujo), de los canales (atención), de la disponibilidad (tiempo); el orden no se salta | La Organización en Tiempo Real |
| **primitivas del canon** (nueve) | AgencyDomain · Botlet · proto-Botlet · Agentlet · Capability · Trust Infrastructure · Asistente vs Agente Autónomo · Faceta · Atribuciones | AgencyDomains (Caps 4–5) |
| **entia** (f.; pl. *entias*; adj. **éntico**) | Forma breve de *entidad de IA*. Un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, recuerda, aprende, y lo que hace tiene consecuencia para ella; por eso se le puede asignar una responsabilidad. Un agente suelto es una herramienta: por él responde quien lo usa. Las dos clases juntas: «personas y entias» | La Organización en Tiempo Real (Cap 9); AgencyDomains la usa como condición de las atribuciones (Cap 5 §8) |
| **Recursos Cognitivos** | El área que responde por las capacidades de todos los que trabajan en la organización, personas y entias: Recursos Humanos más **Recursos Énticos**. Evalúa en la sombra; decide quien tiene la autoridad que se delega. Mientras el área no existe, evalúa Recursos Énticos | La Organización en Tiempo Real (Cap 9) |
| **dupla** y **sombra** | Las dos maneras de delegar. La dupla es una persona y su alero: desde el primer día ella decide y él ejecuta. La sombra es para el trabajo que pasa entero de personas a entias: las personas lo siguen haciendo, las entias lo hacen en paralelo y sin efecto, y el día que se decide el traspaso pasa entero | AURA (La Montaña, «El Método») |
| **alero** (o **alera**) | La entia de una persona: trabaja con ella y ejecuta desde el primer día lo que ella decide, con permisos y atribuciones que nunca exceden los suyos. En inglés, *wingman*. No se iguala a Botler ni a Asistente, que son términos de *AgencyDomains* | La Organización en Tiempo Real (donde se define); AURA lo usa en Wingworking y en La Montaña (refugio Delegación) |
| **atribuciones** | Lo que una entia puede decidir sola, hasta dónde y en qué casos eleva la decisión; se fijan como las de un cargo. Solo las recibe una entia. Nadie delega más de lo que recibió, y el registro guarda la cadena de delegación | AgencyDomains (novena primitiva) |
| **autoridad delegada** | La autoridad se delega, no se transfiere: se puede delegar toda la que consiste en decidir y operar, y quien la delegó puede limitarla o retirarla. El techo lo fija quien gobierna la organización; el ritmo, la evidencia, que junta Recursos Cognitivos y con la que decide quien tiene la autoridad que se delega. Ante la ley y ante terceros responde hoy la organización y, por ella, personas | AURA (MOTOR, «La autoridad delegada»; La Montaña, el último tramo) · La Organización en Tiempo Real (Cap 8, «La autoridad delegada») |
| **Fábrica** | Los agentes de la organización forjando, sin personas en la línea, las piezas con que trabajan, incluidos agentes forjadores que alimentan el catálogo de todos; vista desde la organización, una fábrica de software propia. Lo nuevo reemplaza a lo viejo por la sombra. El **taller** es su versión básica, con personas en la línea. No es la «fábrica de interrupciones» de La Organización en Tiempo Real ni las «fábricas de agentes» de AgencyDomains | AURA (La Montaña, refugio de los sistemas) · AgencyDomains (la forja de Botlets y proto-Botlets) |
| **gemelo digital de la operación** | El modelo de la operación, sincronizado en tiempo real, que los agentes consultan como fuente de verdad: el Digital Twin Descriptivo de MOTOR. «Gemelo digital» nombra solo modelos de cosas, nunca a un agente | AURA (MOTOR, nivel 4; La Montaña, el campamento alto) |
| **La Montaña** y sus términos | El itinerario de AURA: cinco **pilares** (personas, sistemas, datos, gobierno, procesos), un **refugio** por pilar (Delegación, Fábrica, Conocimiento, Coordinación, Mirador), cinco **senderos** que salen de un **campamento base** con nombre de dolor, el **cortafuegos**, los **escollos**, el **campamento alto**, la **cumbre** (la organización en tiempo real, plena), la **perilla**, la **sombra** y las **rebanadas** | AURA (Parte IV) |
| **las cuatro preguntas de AURA** | ¿Dónde estoy? (IRIS y MOTOR) · ¿sobre qué terreno? (Data Canon y Wingmap) · ¿qué hago primero? (Casos de Uso) · ¿por dónde subo? (La Montaña). No son las cuatro preguntas del tránsito, una por libro | AURA (Epílogo) |

**Mapa de propiedad conceptual:** *La muerte del software como lo conocemos* es dueño del punto de partida (el software como lo conocemos, la tranquilidad comprada, el sistema de la verdad y su contrato de verdad, las capas de control). *La Organización en Tiempo Real* es dueño del retrato del destino (las cuatro caras — El salto cuántico, Postchat, El Estado Mayor, La guardia —, la persona como infraestructura, el presupuesto de atención, los M&Ms y el &, el modo agentivo, los siete mecanismos, la representación, la organización inteligente), del **alero**, de la **entia** y de **Recursos Cognitivos**, que define. *AURA* es dueño de la medición y la ruta (IRIS, MOTOR, Data Canon, Wingmap, casos de uso, porcentaje agentivo, y La Montaña con sus pilares, refugios y senderos, la **Fábrica** como refugio, el taller, el **gemelo digital de la operación** y el método, con la **dupla** y la **sombra**), y enuncia con *La Organización en Tiempo Real* la doctrina de la **autoridad delegada**. *AgencyDomains* es dueño de la arquitectura (las cuatro capas, las nueve primitivas con las **atribuciones** y la cadena de delegación, CRUDLEX, la forja de Botlets, el mercado, Vergis). Ante duda sobre un término compartido, la definición operativa vive en el libro dueño.

## Cómo leer este documento

Los cuatro manifiestos que siguen son los canónicos de cada libro, **completos y verbatim**, en el orden de la trilogía. Cada uno conserva su propio frontmatter, su versión y su regla de precedencia («el libro humano gana»). Los separadores `═══` marcan el cambio de volumen.

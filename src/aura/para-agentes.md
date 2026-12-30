---
título: AURA — Manifiesto canónico para agentes
edición: Segunda edición · v2.1 · Diciembre 2026
fuente_canónica: libro-aura-v2.1 (libro humano)
licencia: GFDL v1.3
audiencia: agentes que deben diagnosticar la capacidad organizacional y razonar dentro del marco AURA
estado: v2.1 — segunda edición; referencias estables
---

# AURA — Manifiesto canónico para agentes

> Extracto estructurado de la edición **v2.1 (segunda edición)** del libro *AURA: Camino Agentivo*. Este documento condensa el vocabulario canónico, los dos modelos diagnósticos (IRIS y MOTOR), las dos especificaciones de terreno (Data Canon y Wingmap), el marco de decisión (Casos de Uso) y el itinerario (La Montaña). La versión humana del libro contiene además motivación, datos de industria, los argumentos completos de los capítulos-paper, ejemplos extendidos y el portafolio ilustrativo de cien casos — todo eso queda fuera de aquí.

> AURA **diagnostica, ordena y recomienda un método**. No recomienda productos, inversiones ni plazos: eso pertenece a la consultoría que estos modelos informan. Este manifiesto permite *ubicar* a una organización en sus dos ejes de capacidad, razonar sobre su siguiente paso y sobre el orden de los que siguen; el método, que es recomendación de quien escribe, dice cómo subir.

## ¿Cómo usar este documento?

- **Es contexto canónico**, no resumen ejecutivo. Cada definición, etapa, nivel y pregunta diagnóstica importa para razonar dentro del marco.
- **Espejo de v2.1** — la edición vigente del libro. Si este documento contradice al libro humano, el libro humano gana.
- **El Instrumento de Diagnóstico** (Anexo A del libro) condensa las diecisiete preguntas diagnósticas de IRIS y MOTOR en forma aplicable, con la regla para situarse (la posición es la última pregunta respondida «sí» con evidencia antes de la primera que no lo consigue; ver §5) y la lectura del par de coordenadas. Se publica para ser usado, incluido el trabajo de consultoría remunerado, con atribución.
- **Vocabulario obligatorio**: los términos en `código` y **negrita** son canónicos. No sustituir por sinónimos. En particular: **agentivo** ≠ **agéntico** (ver §2) — la distinción es de tesis, no de estilo. El destino se llama **organización en tiempo real**, y su par, **organización en línea**; «empresa en tiempo real» y «empresa en línea» no se usan. Una **entia** es una entidad de IA: un agente con identidad propia y con historia, al que se le puede asignar una responsabilidad; en este libro, el agente al que se le encarga algo es una entia. Se escribe siempre en minúscula; su plural es **entias** y su adjetivo, **éntico**. Las dos clases juntas son **personas y entias**. La función que responde por las capacidades de todas ellas es **Recursos Cognitivos**, con dos lados: **Recursos Humanos** y **Recursos Énticos**. La entia de una persona es su **alero** (o **alera**), no su «gemelo digital» ni su «copiloto»; tampoco se iguala a asistente, que es un rol. Lo que una entia puede decidir son sus **atribuciones**. IRIS y MOTOR son **modelos de capacidad**: sus etapas y niveles son niveles de capacidad. **Gemelo digital** nombra solo modelos de cosas — una operación, una organización, un mercado —, nunca a un agente.
- **Convenciones MUST/SHOULD** en sentido RFC 2119, usadas con moderación: AURA diagnostica, ordena y recomienda un método; sus pocos imperativos son estructurales (la acumulación con que se lee la posición, pre-condiciones bloqueantes, honestidad del ROI, la autoridad se delega y no se transfiere). El itinerario, el método, el Sweet Spot y los demás juicios de quien escribe van rotulados como recomendación u opinión, nunca como MUST.
- **Estado v2.1**: el libro está publicado como segunda edición en agencydomains.org. Los términos, las estructuras y la numeración son estables: lo que cambie se anunciará en el `CHANGELOG.md` del libro.
- **Serie**: este es el Libro III de la Trilogía del Mundo Agentivo, en cinco partes: cuatro libros y una implementación de referencia — I *La muerte del software como lo conocemos* (el punto de partida) · II *La Organización en Tiempo Real* (el destino) · III **AURA** (la ruta) · IV *AgencyDomains* (el vehículo) · A *Vergis*, la implementación de referencia (las llaves; código). Cada libro tiene su manifiesto propio. Los términos compartidos (la Línea Nadella, agentivo, organización en tiempo real, alero, atribuciones, Trust Infrastructure) conservan la definición del libro dueño, según el mapa de propiedad del manifiesto unificado.

---

## 1 · Vista panorámica

```
                                   AURA
               Arquitectura Unificada de Referencia Agentiva
                                     │
        ┌──────────────────┬─────────┴────────┬───────────────────┐
        ▼                  ▼                  ▼                   ▼
   PARTE I ·          PARTE II ·         PARTE III ·         PARTE IV ·
   EL SABER           EL HACER           EL PORTAFOLIO       EL ITINERARIO
        │                  │                  │                   │
   IRIS (modelo,      MOTOR (modelo,     Casos de Uso        La Montaña
   10 etapas)         7 niveles)         (marco: CU/SV ·     (itinerario:
        │                  │             3 dimensiones ·     5 refugios ·
   Data Canon         Wingmap            Citizen/City/DUAL)  5 senderos ·
   (gobernanza        (levantamiento                         1 cumbre)
   del dato)          de procesos)

   Las cuatro preguntas:
   ¿dónde estoy?         IRIS + MOTOR           (el par diagnóstico)
   ¿sobre qué terreno?   Data Canon + Wingmap   (el terreno)
   ¿qué hago primero?    Casos de Uso           (el primer paso)
   ¿por dónde subo?      La Montaña             (el orden de lo demás)
```

**La convergencia** — cuatro conceptos se unifican en AURA:

- **Inteligencia Organizacional** es la capacidad que se mide — el *qué*. (IRIS mide este eje: el SABER.)
- **Automatización Organizacional** es la capacidad de ejecutar — el *quién*. (MOTOR mide este eje: el HACER.)
- **Organización en Tiempo Real** es el resultado organizacional de ambas capacidades maduras — el *para qué*.
- **IA Agentiva** es el mecanismo habilitador — el *cómo*.

**Declaración de visión:** el tránsito va de la **organización en línea** — donde personas usan herramientas para acceder y entender datos — a la **organización en tiempo real** — donde personas diseñan y gobiernan sistemas inteligentes que autónomamente detectan, interpretan, deciden y actúan sobre la información del negocio. AURA diagnostica ese tránsito en dos ejes y lo ordena en un itinerario, La Montaña, que lleva a la organización en tiempo real plena. AURA diagnostica, ordena y recomienda un método; no recomienda productos, inversiones ni plazos.

---

## 2 · El paradigma — conceptos fundantes

### Agéntico vs agentivo

- **Agéntico** (*agentic*): los agentes complementan las aplicaciones existentes. Los empleados siguen abriendo Excel, Salesforce, Power BI — con copilotos. Las interfaces persisten. **Evolución incremental.**
- **Agentivo**: los agentes reemplazan las interfaces tradicionales. Los empleados dejan de abrir aplicaciones e interactúan con agentes que ejecutan en su nombre. Las aplicaciones sobreviven un tiempo como backend invisible, hasta que también se reemplazan; la interfaz colapsó. **Transformación fundamental.**

**La Línea Nadella** — la frontera entre ambos mundos, formulada como pregunta divisoria: *¿sus empleados todavía abren aplicaciones para hacer su trabajo?* Sí → mundo agéntico. No → mundo agentivo.

**El porcentaje agentivo** — indicador operativo de cruce: fracción de las tareas que un empleado puede delegar por completo a un agente sin abrir una aplicación. Bandas: 0–20 % mundo agéntico · 20–50 % aproximación · 50–80 % cruce en curso · 80–100 % mundo agentivo. Complementa a IRIS/MOTOR (capacidades internas) midiendo la **posición** respecto del tránsito; se mide por función, no como promedio único.

### La Pirámide del Valor de los Datos

Cuatro capas ascendentes: **DATOS** (registros crudos en sistemas) → **INFORMACIÓN** (datos con contexto y estructura) → **CONOCIMIENTO** (análisis, patrones, comprensión) → **ACCIÓN** (ejecución autónoma gobernada). La industria invirtió décadas en las dos capas inferiores; el salto información→conocimiento es dolorosamente lento y el salto conocimiento→acción prácticamente inexistente — no por la tecnología sino porque **hay humanos en el medio**.

### Organización en línea vs organización en tiempo real

- **Organización en línea**: *accede* — datos actualizados, dashboards al día — pero depende de que un humano mire, interprete y decida.
- **Organización en tiempo real**: *reacciona* — detecta, interpreta, decide y actúa de forma continua y autónoma. Empieza en la etapa 5 de IRIS, con el acceso sin intermediarios; la reacción autónoma comienza en la 7, y es plena en la 10; la plena es la cumbre de La Montaña (§9).

### El Salto Cuántico

El colapso del costo de una pregunta analítica **de semanas a segundos**. Disuelve el racionamiento de preguntas: la capacidad analítica se vuelve elástica, la iteración reemplaza a la especificación, las preguntas que nunca se hacían se hacen. Es condición habilitante de todo lo demás y la frontera entre fundamentos y organización en tiempo real (en IRIS: salto 4→5).

### El ciclo de inteligencia continua

El ciclo clásico (Descriptive → Diagnostic → Predictive → Prescriptive → humano decide) es lineal y humano-dependiente. El ciclo nuevo es continuo, agente-ejecutado y humano-gobernado:

```
Percibir → Interpretar → Decidir → Actuar → Aprender ─┐
   ▲                                                  │
   └──────────────────────────────────────────────────┘
```

El cambio crítico: el paso de recomendación a acción ya no espera a un humano — un agente ejecuta, monitorea el resultado y ajusta, dentro de límites gobernados.

El ciclo completo ocurre en dos lugares: en las personas y en las **entias**, que tienen identidad propia y una historia que no dependen de la herramienta ni del modelo sobre los que corren. En este libro, el agente al que se le encarga algo es una entia. Un agente suelto también percibe, interpreta, actúa y aprende, pero lo que aprende se queda en su herramienta y en su modelo; lo que hace no se le puede atribuir, y por eso no se le asigna una decisión. En el método que propone *La Montaña*, el primer día percibir y actuar pasan a la entia, e interpretar y decidir siguen en la persona; con los meses, ella interpreta y recomienda; en el último tramo, decisiones concretas pasan a ella, una por una.

### Tres ejes de cambio profundo

1. **De consumir información a gobernar agentes** — las personas pasan de consumir dashboards a diseñar reglas y supervisar sistemas autónomos.
2. **De arquitectura para humanos a arquitectura para agentes** — capas semánticas donde agentes razonan, knowledge graphs, flujos en tiempo real; calidad de dato = accionabilidad, no solo limpieza.
3. **De gobernanza de acceso a gobernanza de autonomía** — la pregunta deja de ser "quién puede ver qué datos" y pasa a ser "qué puede hacer un agente, bajo qué condiciones, con qué trazabilidad".

### Coexistencia evolutiva

Principio fundamental de AURA: **cada etapa/nivel no invalida al anterior — lo subsume.** El data warehouse no muere de golpe: se integra como fuente que los agentes consumen, y también se reemplaza. La organización en línea no desaparece: se convierte en el cimiento de la organización en tiempo real. Mientras dura, la transformación es un modelo híbrido donde cambia la proporción, no una demolición de golpe.

---

## 3 · IRIS — el eje SABER

**IRIS (Modelo de Capacidad de Inteligencia Organizacional)** mide la trayectoria de una organización desde datos fragmentados hasta un ecosistema de inteligencia auto-gestionado, en **10 etapas** agrupadas en **5 niveles**. Es un modelo **diagnóstico**: evalúa en qué etapa está la organización y qué significa; no prescribe qué implementar.

### Las 10 etapas

| # | Etapa | Una frase | Pregunta diagnóstica |
|---|---|---|---|
| 1 | **Fragmentada** | Datos dispersos sin conexión | *¿Si le pido a dos personas de áreas diferentes el mismo indicador, obtendré el mismo número?* |
| 2 | **Sistematizada** | Captura ordenada en sistemas definidos | *¿Hay un sistema definido para capturar las transacciones clave del negocio, con reglas de registro consistentes?* |
| 3 | **Centralizada** | Repositorio central con BI clásico | *¿Existe un data warehouse centralizado con dashboards que los usuarios de negocio consultan regularmente?* |
| 4 | **Modelada** | Capa semántica y definiciones gobernadas | *¿Las métricas clave del negocio tienen una definición única y gobernada que toda la organización comparte?* |
| 5 | **Accesible** | Acceso libre bajo demanda · inicio de organización en tiempo real | *¿Un gerente puede obtener una respuesta analítica que no estaba pre-construida en un dashboard, en minutos en lugar de semanas?* |
| 6 | **Contextual** | Información contextual y adaptativa | *¿El sistema es capaz de cruzar fuentes y enriquecer una respuesta con contexto relevante que el usuario no pidió explícitamente?* |
| 7 | **Proactiva** | La información busca al usuario | *¿Los responsables de negocio reciben información relevante antes de pedirla, con contexto suficiente para actuar?* |
| 8 | **Bidireccional** | Acción autónoma gobernada | *¿Existen agentes que ejecutan acciones operativas autónomamente con trazabilidad, dentro de reglas que los humanos definen y supervisan?* |
| 9 | **Coordinada** | Coordinación cross-domain | *¿Los agentes de diferentes áreas del negocio se comunican entre sí para coordinar acciones con información consistente?* |
| 10 | **Orquestada** | Ecosistema auto-gestionado · organización en tiempo real plena | *¿El ecosistema de información evoluciona autónomamente — identificando gaps, mejorando modelos, y optimizando flujos — con supervisión humana solo a nivel estratégico?* |

**Etapa 8, quién da la autoridad.** La autoridad con que actúa el agente se la dio la organización. Lo que decide el alero de una persona porque ella se lo pasó no cuenta para esta etapa.

### Los 5 niveles y el mapeo a la Pirámide

| Nivel | Etapas | Capa de la Pirámide | Trayectoria |
|---|---|---|---|
| **I · Fundacional** | 1–2 | DATOS | Fundamentos (organización en línea) |
| **II · Estructurada** | 3–4 | INFORMACIÓN | Fundamentos (organización en línea) |
| **III · Dinámica** | 5–6 | CONOCIMIENTO | Organización en tiempo real |
| **IV · Activa** | 7–8 | ACCIÓN | Organización en tiempo real |
| **V · Inteligente** | 9–10 | ACCIÓN | Organización en tiempo real |

**El Salto Cuántico es el salto 4→5** — la frontera entre fundamentos y organización en tiempo real. Las fronteras de nivel son los saltos 2→3, 4→5, 6→7 y 8→9. Los tres saltos de mayor magnitud (Medio-Alto) son 4→5 (democratización del acceso), 7→8 (acción autónoma) y 9→10 (auto-gestión del ecosistema).

### Las 6 dimensiones de evaluación

Datos & Arquitectura · Capacidades Analíticas · Personas & Cultura · Gobernanza · Modelo Operativo · Valor de Negocio. Una organización puede estar en etapas distintas según la dimensión.

**¿Cómo se comunica?** Los 5 niveles sirven para la conversación ejecutiva; las 10 etapas, para el diagnóstico táctico y el seguimiento. El primer diagnóstico estratégico es de qué lado de El Salto Cuántico está la organización.

### Reglas de uso (MUST)

- **La etapa general la fija la dimensión más baja** — es el cuello de botella real.
- **Acumulación**: cada etapa incluye los cimientos de las anteriores. La posición es la última etapa que se cumple sin huecos; las capacidades sueltas de más arriba se registran como exposición.

### Recomendación de quien escribe (no es regla de la escala)

**Recomendación de quien escribe, que no es parte de la escala:** no intentar una etapa sin los cimientos de las anteriores. Intentar llegar a la Etapa 7 sin haber resuelto la Etapa 4 (capa semántica) resultará en agentes que producen resultados poco confiables.

### ¿Cómo se comprueba un «sí»? (notas del Anexo A)

**Un «sí» exige evidencia, no intención.** Si no se puede mostrar funcionando hoy, es un no.

- **Etapa 1.** Se responde pensando en los **indicadores oficiales** del negocio: para salir de la etapa 1 basta con que esos coincidan; un «sí» pleno, con cualquier indicador y cualquier par de áreas, anticipa la etapa 4. Los dos números se piden con la misma fecha de corte. Si no se pueden pedir así, se anota y no cuenta como «sí». Si con la misma fecha difieren, se anota por qué, si alguien lo sabe.
- **Etapa 3.** El «sí» se muestra con dos fechas de un tablero oficial: la del dato más reciente que trae y la de la última vez que lo abrió alguien del negocio, no del equipo que lo construyó. La primera se lee contra la frecuencia con que ese tablero dice actualizarse. Que la carga haya terminado sin error no prueba que haya llegado un dato nuevo.
- **Etapa 4.** La evidencia son tres métricas oficiales. De cada una se muestra la definición escrita, el nombre de quien responde por ella y un cálculo que alguien que no la definió hizo con los datos reales, y que llega al mismo número que se publica. Una definición aprobada que todavía nadie ha podido calcular no cuenta como evidencia.
- **Etapa 5.** El «sí» exige además que **dos gerentes que hagan la misma pregunta obtengan la misma respuesta**, y que esa respuesta sea correcta: llegar rápido y ser igual para los dos no lo prueba. La evidencia de que es correcta son algunas preguntas reales del negocio cuya respuesta ya se conocía, revisadas por alguien distinto de quien construyó el sistema. Se anota cuántas salieron bien, a medias, mal o sin respuesta. Sin esas dos condiciones, lo que hay es un copiloto sobre datos sin gobernar, no la etapa 5.
- **Etapa 6.** La evidencia son **dos casos concretos** de respuestas que trajeron contexto que nadie pidió, no la capacidad declarada del proveedor.
- **Etapa 7.** La evidencia es una alerta real **con su porqué** («X bajó porque Y, y eso afecta Z»), no el correo automático de un dashboard cuando se cruza un umbral.

---

## 4 · MOTOR — el eje HACER

**MOTOR (Modelo de Capacidad de Automatización Organizacional)** mide el grado de automatización de los procesos en **7 niveles**. Su pregunta fundamental: **¿quién ejecuta el trabajo en tu organización — humanos, humanos asistidos, o agentes autónomos?** Es diagnóstico: no recomienda productos, inversiones ni plazos.

### Los 7 niveles

| # | Nivel (ES · EN) | ¿Quién ejecuta? | Pregunta diagnóstica |
|---|---|---|---|
| 1 | **Invisible** · Shadow AI | Humanos (la IA es riesgo oculto) | *¿Saben cuántas herramientas de IA se usan en la organización, quién las usa, y qué datos se comparten con ellas?* |
| 2 | **Confiable** · Trusted | Humanos con copiloto gobernado | *¿Tienen herramientas de IA oficiales con gobernanza, audit trails y protección de datos sensibles implementadas?* |
| 3 | **Colaborador** · Collaborator | Humanos delegan y deciden; agentes ejecutan | *¿Los empleados delegan tareas completas a agentes de IA — definiendo el objetivo y recibiendo el resultado — en lugar de solo pedir asistencia puntual?* |
| 4 | **Analista** · Analyst | Agentes 24/7; humano solo en excepciones (>95% autonomía) | *¿Tienen agentes operando 24/7 coordinados entre sí, consultando un modelo digital del sistema, con intervención humana solo en excepciones?* |
| 5 | **Especialista** · Specialist | Agentes con predicción propietaria (moat) | *¿Tienen agentes especialistas con capacidad de predecir eventos y simular escenarios usando datos propietarios que la competencia no puede replicar?* |
| 6 | **Gerente** · Manager | Agentes gestionan equipos, presupuestos y recursos | *¿Tienen agentes con autoridad para asignar trabajo, gestionar presupuestos o tomar decisiones de gestión respaldadas por un modelo digital de toda la organización?* |
| 7 | **Autoridad** · Authority | Agentes en el liderazgo estratégico, redes inter-organizacionales | *¿Tienen agentes que participan en decisiones estratégicas con un modelo digital del ecosistema completo — competencia, mercado, regulación — y simulación de futuros a largo plazo?* |

### Mapa de transiciones (señales diagnósticas, no prescripciones)

| Transición | Nombre | Naturaleza del cambio |
|---|---|---|
| 1→2 | **Trust Infrastructure** | De riesgo a gobernanza |
| 2→3 | **Wingworking** | De asistencia a delegación |
| 3→4 | **Agentic Infrastructure** + DT Descriptivo | De delegación a autonomía |
| 4→5 | **Marketplace de Agentes** + DT Predictivo | De genérico a especializado |
| 5→6 | **Organización Autónoma** + DT Organizacional | De capacidades a autoridad |
| 6→7 | **Social Agentic** + DT del Ecosistema | De intra-org a ecosistema |

### Digital Twins como dimensión diagnóstica

| Nivel | Tipo de Digital Twin | Responde |
|---|---|---|
| 1–3 | No existe | — |
| 4 | **Descriptivo** (infraestructura/operaciones, tiempo real) | ¿qué tengo? ¿qué está pasando? — sin predicción ni simulación |
| 5 | **Predictivo/Prescriptivo** (dominio técnico; requiere 5–10 años de datos propietarios) | ¿qué va a pasar? ¿qué pasa si hago X? |
| 6 | **Organizacional** (personas + finanzas + operaciones + interdependencias) | ¿qué impacto tiene esta decisión en toda la organización? |
| 7 | **del Ecosistema** (org + competencia + mercado + regulación) | ¿qué oportunidades estratégicas existen? |

### Diferenciadores críticos entre niveles adyacentes

- **2 vs 3**: en Nivel 2 la IA asiste *dentro* de la tarea del humano; en Nivel 3 ejecuta *la tarea completa* end-to-end (el humano define y valida).
- **3 vs 4**: el nivel se reconoce por quién decide, y no por la forma del flujo. Nivel 3: **decide una persona**, caso a caso o con un flujo que ella fijó, o su propio alero en lo que ella le pasó; sin modelo digital. Nivel 4: **deciden los agentes**, con autoridad que les dio la organización; operan 24/7, coordinados y con Digital Twin Descriptivo.
- **4 vs 5**: Nivel 4 *reacciona* al estado actual (reglas + análisis, sin simulación); Nivel 5 *predice y prepara* antes del evento (simulación de escenarios). Señal Build vs Rent: importa tener la capacidad predictiva operando, no cómo se obtuvo.
- **5 vs 6**: Nivel 5 es DT de dominio técnico con capacidades propietarias; Nivel 6 es DT de TODA la organización y **autoridad organizacional** (agentes gestionan personas y presupuestos).
- **6 vs 7**: Nivel 6 optimiza la organización existente (intra-org, horizonte 6–24 meses); Nivel 7 propone cambiar el juego (inter-org, horizonte 5–10 años, M&A, nuevos mercados).

### Assessment rápido (8 preguntas)

1. ¿Inventario completo de herramientas de IA? No → N1 · Sí con gobernanza → N2+
2. ¿Políticas formales de uso de IA con enforcement? No → N1 · Sí → N2+
3. ¿Trust Infrastructure (tokenización, audit trails)? No → N1 · Sí → N2+
4. ¿Delegan tareas completas end-to-end a agentes? Si es así, ¿quién decide? No delegan → N2 · Decide una persona, o su propio alero en lo que ella le pasó → N3 · Deciden los agentes, con autoridad dada por la organización → N4+
5. ¿Digital Twin Descriptivo en tiempo real? No → N3 o inferior · Sí → N4+
6. ¿Agentes 24/7 con coordinación multi-agente? No → N3 o inferior · Sí → N4+
7. ¿Agentes especialistas con predicción/simulación? No → N4 o inferior · Sí con DT Predictivo → N5+
8. ¿DT Organizacional o del Ecosistema? No → N5 o inferior · Organizacional → N6 · Ecosistema → N7

### ¿Cómo se comprueba un «sí» en MOTOR? (notas del Anexo A)

- **Niveles 1 y 2.** Un «sí» al nivel 2 presupone el «sí» al nivel 1. El par «no a la 1, sí a la 2» no es una isla: la transición 1→2 está a medio cruzar, y el diagnóstico es nivel 1.
- **Nivel 2.** *Audit trails*: registro auditable de quién usó qué herramienta, para qué y con qué datos.
- **Nivel 4.** El «sí» exige las cuatro condiciones de la pregunta: 24/7, coordinación, modelo digital y humano solo en excepciones. Si falta una, el nivel es el anterior.
- **Nivel 5.** La evidencia es la predicción operando (el evento anticipado, la simulación usada para decidir) y los años de datos propios que la alimentan. La ventaja sobre la competencia no se exhibe, se infiere.

### Reglas de uso (MUST)

- **Acumulación**: cada nivel incluye los cimientos de los anteriores. La posición es el último nivel que se cumple sin huecos; las capacidades sueltas de más arriba se registran como exposición. Una organización que muestra capacidades del Nivel 4 sin la gobernanza del Nivel 2 está en el Nivel 1. La acumulación dice cómo se lee la posición, no cuál es el techo, y ningún techo alto exime de los cimientos de los niveles que hay debajo.
- **El nivel general lo fija la dimensión más baja** (mismas reglas de cuello de botella que IRIS; dimensiones: Infraestructura & Agentes · Autonomía Operacional · Personas & Cultura · Gobernanza · Digital Twins · Valor de Negocio).
- **La autoridad se delega, no se transfiere** (MUST): la autoridad de los Niveles 6 y 7 es delegada, dentro de **atribuciones** que fija quien gobierna la organización (sus dueños y, por ellos, su directorio); se puede delegar toda; quien delega puede revisarla y retirarla, y sigue respondiendo por lo que delegó; una entia puede delegar en otra, y nadie delega más de lo que recibió. Reducir las atribuciones de una entia no hace retroceder de nivel a la organización. Cada eslabón **responde** ante quien le delegó, aunque reparta el trabajo. A un agente se le puede asignar una responsabilidad cuando es una **entidad de IA**, una **entia**: tiene identidad propia y una historia, escritas fuera de cualquier herramienta y de cualquier modelo. Un agente suelto no tiene identidad ni historia propias: puede recordar y aprender, pero eso vive en su herramienta y en su modelo, lo que hace no se le puede atribuir, y por él responde quien lo usa. Ante la ley y ante terceros responde hoy la organización y, por ella, personas; qué actos de una entia la obligan lo fija cada país. El techo lo fija, por decisión, quien gobierna la organización. Cuánto decide hoy cada entia queda siempre por debajo de ese techo, y se puede cerrar cuando se quiera.

### Recomendación y opinión de quien escribe (no son reglas de la escala)

**Abrir la perilla con evidencia.** El ritmo lo fija la evidencia. *La Montaña* recomienda abrir con ella lo que decide cada entia, y propone cómo reunirla (la sombra, §9).

**Recomendación de quien escribe, que no es parte de la escala:** no intentar un nivel sin los cimientos de los anteriores. Una organización que intenta operar en Nivel 4 sin haber resuelto la gobernanza del Nivel 2 genera riesgo, no valor.

**Sweet Spot, opinión de quien escribe.** A juicio de quien escribe, el Nivel 4 (Analista) es el de mejor balance entre retorno, riesgo e inversión, y será el nuevo baseline del mercado para 2030; MOTOR no lo mide. Las estimaciones de distribución de mercado del libro son referenciales y son opinión de quien escribe: MOTOR no las mide.

---

## 5 · El par diagnóstico

IRIS y MOTOR son **ortogonales**: una organización puede estar alta en uno y baja en el otro. Los cuatro cuadrantes:

- **Sabe todo, hace manual** (IRIS alto, MOTOR bajo): dashboards impecables, decisiones embotelladas.
- **No sabe, pero automatiza a ciegas** (MOTOR alto, IRIS bajo): velocidad sin dirección — el cuadrante de riesgo.
- **No sabe, no hace**: el punto de partida.
- **Sabe todo y ejecuta solo**: el destino — la organización en tiempo real, gobernada por personas: ellas fijan las atribuciones de sus entias. Cada entia responde ante quien le delegó, y ante terceros responde hoy la organización y, por ella, personas.

### ¿Cómo se toma la posición? (Anexo A)

- **Los dos ejes se responden por separado.** No se promedian.
- **Cada eje se recorre en orden, desde su primera pregunta.** La primera se lee al revés: la etapa 1 y el nivel 1 describen un estado del que se sale, y un «no» rotundo a la pregunta 1 es el diagnóstico.
- **Desde la pregunta 2, cada «sí» con evidencia avanza la posición.** El primer «no», «más o menos», «en algunas áreas» o «estamos en eso» marca la frontera, y ahí está el diagnóstico.
- **Los «sí» posteriores a la frontera son islas, no etapas.** Se registran como exposición y no cambian la posición.
- **Si las respuestas difieren según el área o la dimensión, manda la más baja.**
- **Se registran tres cosas:** el par de coordenadas, la pregunta donde se detuvo cada eje y las islas.

**Un diagnóstico AURA completo tiene tres componentes:** posición IRIS + posición MOTOR + mix de prioridad Citizen/City/DUAL para el roadmap (§8). El dolor que elige el sendero de La Montaña (§9) no es un componente del diagnóstico: lo nombra quien dirige, después de él.

**Una recomendación, aparte del resultado.** Recomendamos no poner agentes a trabajar antes de tener la gobernanza: identidad propia, permisos y registro. Los datos no hace falta ordenarlos antes, salvo que el sendero empiece por ellos.

---

## 6 · Data Canon — la gobernanza del dato (especificación de terreno del SABER)

**Tesis.** Data Mesh prescribió descentralizar el ownership del dato por dominio. Dos fuerzas erosionan esa prescripción, y se les suma un argumento de gobierno corporativo: (1) los tres modos de falla que Dehghani atribuía a las arquitecturas centralizadas son **límites de escala cognitiva humana**, y la era agentiva los eleva en un orden de magnitud; (2) **la semántica no se inventa: se adopta** — las industrias maduras la externalizaron en estándares (SID/TM Forum, BIAN, ACORD, IFRS/IAS 41, GS1); donde hay estándar, no hay nada local que distribuir; (3) el ownership distribuido pone al definidor de cada cifra a cargo de cómo se reporta esa cifra — un **riesgo de agencia** (Jensen & Meckling) que un marco de control interno (espíritu SOX/COSO) no toleraría. Conclusión sobre-determinada: la recentralización del núcleo agency-crítico es *posible* (era agentiva) y *exigida* (control interno).

**Data Canon** = Data Fabric con principios de *gobernanza* de Mesh, **anclados a un canon central**, operado por agentes, responsable ante el directorio.

**No afirma** que Data Mesh estuviera equivocado, que la recentralización sea gratis, ni que todas las capacidades agentivas que asume estén maduras hoy. El patrón provee la precondición arquitectónica de un ambiente de control; no es, por sí solo, cumplimiento.

### Las tres funciones

| Función | Data Mesh | Data Canon |
|---|---|---|
| **Especificación** (semántica, calidad) | El dominio | El **estándar de industria** (donde existe) + la **autoridad del canon** (lo agency-crítico) + **grupos federados** (core propio no sensible) |
| **Ejecución** (mover, transformar, conformar) | El dominio o la plataforma | La **plataforma agentiva** |
| **Responsabilidad** | El dominio | El **directorio** (adopta estándares) + la **autoridad del canon** + los **grupos federados** (brechas, ensamblaje) |

Regla estructural: **el área medida por una cifra no controla cómo se define esa cifra** (segregación de funciones; control preventivo, no detectivo).

### Las dos capas de gobernanza

- **La autoridad del canon** — central, *delgada*. Custodia la semántica canónica de reporte, las reglas de supervivencia, la política de calidad y la calibración del sistema agentivo. Ratifica; no opera.
- **Los grupos federados de conformidad** — uno por dominio/capa, *ligeros*, cada uno ligado a su foro de estándares. Hacen triaje de brechas, enlace con el foro y modelado del dato propietario no agency-crítico. Lo que toca cifras de reporte sube a ratificación.

La federación está **anclada**: el anclaje impide el problema de agencia; la federación impide que el centro se vuelva una "diva" (punto único de dependencia).

### El estándar-mosaico

El ancla semántica externa varía por industria: telco/banca/seguros tienen modelo único maduro; un conglomerado diversificado **ensambla** su estándar corporativo por capas (contable: IFRS/IAS 41/XBRL — fuerte; trazabilidad: GS1 — fuerte; I+D: BrAPI/MIAPPE — bueno en su nicho; operaciones de campo: parcial; core comercial propio: sin estándar → lo define el canon + grupo federado).

### Arquitectura: el medallion se queda en tres pisos

**Bronze** (crudos fieles por fuente — replicación exhaustiva legítima, "vertedero por diseño") · **Silver** (conformado al modelo canónico/estándar-mosaico) · **Gold** (productos de datos **materializados, selectivos**). Con capa semántica agentiva sobre Silver, **el consumo por defecto es virtual**: el agente compone cualquier vista conforme al canon al vuelo; un mart Gold es la forma cacheada de un patrón que se *ganó* materializarse (volumen, SLA externo, snapshot regulatorio, feature store). El tiempo real lo da Silver + agente, no la cantidad de marts.

### La política de calidad (un solo nivel, estructural, de directorio)

| # | Garantía | Cubre |
|---|---|---|
| 1 | **Tiempo real** | Frescura (piso objetivo; materialización por fases) |
| 2 | **Fiel al origen** | Exactitud/completitud no introducida por la plataforma (acotada por el origen) |
| 3 | **Linaje completo** | Procedencia/trazabilidad — el audit trail |
| 4 | **Conforme al estándar (mosaico)** | Validez — binaria, verificable por máquina |
| 5 | **Reconciliado por reglas de supervivencia** | Consistencia cross-sistema; el golden record sin juicio ad hoc del interesado |

### Falsadores (la tesis se debilita si…)

El dato propietario resulta el grueso del valor, no el margen · las brechas con el estándar no convergen · las capacidades agentivas tienen techo más bajo del asumido · "tiempo real" es infactible para fuentes críticas · el argumento de control no mueve al directorio. Diseño para degradar con gracia: si una capacidad agentiva no rinde, el fallback es trabajo humano en los grupos federados, no el colapso del modelo.

---

## 7 · Wingmap — el levantamiento agentivo (especificación de terreno del HACER)

**Definición.** Técnica de levantamiento agentivo de la inteligencia operacional: un agente de IA con acceso de **lectura** a los canales digitales corporativos (correo, mensajería, repositorios, calendarios, sistemas transaccionales) reconstruye, **sin entrevistas ni talleres**, **dos mapas vivos y conectados**: el mapa del proceso (cómo se ejecuta el trabajo) y el grafo del flujo de información (qué dato se origina dónde, quién lo transforma, hacia dónde viaja). Opera de ordinario primero en modo pasivo (observación) y, con condiciones, en modo activo (**Wingworking**: el usuario opera vía su alero); una persona puede entrar directamente al modo activo por delegación individual y voluntaria.

**Hipótesis (tres componentes encadenados):** (1) la inteligencia organizacional accionable no se obtiene preguntando — los ejecutores no pueden articular en abstracto lo que ejecutan en concreto (conocimiento tácito, BAU saturado, descripción políticamente situada); (2) sí se puede reconstruir observando los rastros digitales que la organización ya genera; (3) la reconstrucción debe ser **dual** — proceso *y* flujo de información.

### Los seis principios rectores

No son axiomas: son guías operativas.

1. **Observación primero, intervención después** — (observar → inferir → validar), no (preguntar → escribir → validar).
2. **Doble plano, no uno solo** — omitir cualquiera de los dos mapas rompe la propuesta de valor.
3. **Trazabilidad común a evidencia** — toda afirmación cita el documento crudo del que se infirió; sin trazabilidad, el output es indistinguible de una alucinación plausible.
4. **Validación distribuida en roles operativos** — embajador del proceso valida procesos; dueño operativo del dato valida flujos. No un comité central.
5. **Modo pasivo antes que activo, salvo por voluntad propia** — por defecto, el modo activo entra en un dominio después de que el pasivo demostró valor. La razón es de orden: lo que se mira antes de delegar se delega ordenado. El sendero que sale delegando invierte el orden, y se entra a él por voluntad: quien quiere trabajar con su alero empieza por ahí, entra con todo su trabajo, y el levantamiento de su dominio se posterga, no se salta. Nadie entra al modo activo por mandato; imponerlo produce abandono.
6. **Producir sustrato, no consumir requerimiento** — el output es un modelo persistente y validado que múltiples destinos consumen (specs de datos, BPM, prompts de agentes operacionales, briefings).

### Las fases (las pre-condiciones son bloqueantes: MUST)

La secuencia es deliberada: saltar fases produce despliegues frágiles. Las fases pueden iterar en paralelo en dominios distintos. Quien decide delegar en su alero puede estar en modo activo antes de que su dominio pase por las fases 1 a 4; su dominio las sigue debiendo.

- **Fase 0 — Pre-condiciones** (bloqueantes): sponsor ejecutivo con autoridad · scope acotado y consentido · embajador del proceso designado · dueños del dato identificados · marco legal/compliance validado para la jurisdicción.
- **Fase 1 — Observación**: mínimo 3 iteraciones del ciclo del proceso más lento Y nunca menos de 2 semanas. Entregable: reporte de cobertura.
- **Fase 2 — Inferencia**: 3–5 mapas de proceso candidatos + 5–10 flujos cross-rol candidatos, con evidencia trazable y confianza por elemento.
- **Fase 3 — Validación dual**: sesiones de 60–90 min; umbrales del primer despliegue: **70%** de mapas de proceso y **60%** de flujos validados sin corrección mayor; si no se alcanzan en dos iteraciones, diagnóstico y decisión del sponsor.
- **Fase 4 — Mantenimiento**: los grafos viven. Métrica clave: **latencia del grafo** (último evento relevante ↔ versión vigente) bajo el umbral acordado (típico: 24–72 h).
- **Fase 5 (opcional) — Modo activo selectivo**: por voluntad, nunca por mandato, de a un dominio a la vez; produce una biblioteca de bots determinísticos, gobernada con disciplina DevOps, cuando el modo pasivo ya identificó el patrón estable.

### Zonas de no aplicabilidad (declarar antes de desplegar)

- **Procesos fuera del rastro digital** (papel, presencial, WhatsApp informal): la cobertura cae — administrativo 70–90%, comercial 40–60%, campo <40%. Elegir pilotos de alta cobertura.
- **Bajo apetito de discovery**: la autorización de observación es decisión política; sin ella la técnica no aplica.
- **Privacidad y compliance**: AI Act, GDPR y análogos, derecho laboral sobre monitoreo — asesoría legal específica, consentimiento informado, tokenización/redacción de PII. No es opcional ni post-hoc.
- **La dependencia humana se desplaza, no se elimina**: el cuello de botella pasa de describir a validar (factor de reducción 4–10×, no cero).
- **Madurez tecnológica**: tasas de inferencia actuales adecuadas para hipótesis validables, no para producción autónoma sin supervisión.

**Alcance de las cifras.** Las de cobertura, validación, latencia, costo y calidad de inferencia son hipótesis razonadas, sostenidas por datos limitados; no son estadística.

### Distinciones de categoría

- **vs process mining clásico**: lo extiende a los canales no estructurados donde el proceso real vive; añade el segundo grafo (flujo de información) que los logs de ERP no pueden capturar.
- **vs consultoría tradicional**: reemplaza el levantamiento artesanal: velocidad y costo, un orden de magnitud cada uno; cobertura de toda la actividad digital del dominio, y continuidad; no reemplaza la interpretación estratégica ni la negociación del cambio.
- **vs copilotos individuales**: el copiloto opera la sesión de un usuario; Wingmap opera el flujo agregado cross-rol.
- **vs AI-builders**: ellos son agentivos para construir, pre-agentivos para correr; Wingmap es agentivo para levantar y produce el sustrato que los agentes de runtime necesitan.

---

## 8 · Casos de Uso — el portafolio (marco de decisión)

Responde la tercera pregunta del camino: **¿qué hacemos primero?** — con un portafolio estructurado, no una lista de ocurrencias.

### CU y SV

- **Caso de Uso (CU)**: bloque atómico — capacidad específica, acotada, *reutilizable*. Se describe por qué hace, por qué la IA lo hace mejor, y qué nivel de capacidad exige de la organización.
- **Solución de Valor (SV)**: configuración estratégica — conjunto de CU integrados que resuelven un problema de negocio completo ante un decisor (problema, solución, métricas, retorno).
- Relación de **composición**: un CU puede venderse solo (modular) o dentro de una SV (integral). El portafolio sano mantiene los dos catálogos vivos y enlazados, con referencias cruzadas completas.

### Las tres dimensiones de clasificación

1. **Nivel de capacidad requerido** — el nivel MOTOR (y, según el caso, la etapa IRIS) que el caso presupone. Ancla el portafolio al diagnóstico: casos del nivel actual = *quick wins*; un nivel arriba = *sweet spot* (la frontera alcanzable); varios niveles arriba = visión declarada, no compromiso.
2. **Beneficiario del impacto** — Citizen / City / DUAL (abajo).
3. **Dominio de negocio** — segmentación temática para filtrar la oferta en segundos ante el foco del decisor.

### El marco Citizen / City / DUAL

| Clasificación | ¿Quién percibe el beneficio? | Función estratégica |
|---|---|---|
| **CITIZEN** | La audiencia externa (ciudadano, cliente, usuario) | Apoyo visible, legitimidad |
| **CITY** | La audiencia interna (la organización) | Eficiencia, compliance, sostenibilidad |
| **DUAL** | Ambas | Consenso: cada actor tiene su victoria visible |

Nació en gobierno local pero es genérico (banca: cliente/compliance; salud: paciente/equipos clínicos; telco: suscriptor/operación de red). Es transversal a IRIS y MOTOR: clasifica por beneficiario, no por eje.

**Dos estrategias canónicas:** **Citizen-First** (visibilidad y legitimidad primero; pool = CITIZEN + DUAL; riesgo: ROI difuso) y **City-First** (eficiencia y alivio interno primero; pool = CITY + DUAL; riesgo: el beneficio no se percibe afuera). Los casos **DUAL son el núcleo común** — la moneda más cara del portafolio: escasean y *se diseñan*. Se pueden combinar. Citizen-First sin haber resuelto la gobernanza de IA (el paso del Nivel 1 al 2 de MOTOR) es visibilidad sobre arena. La estrategia se elige por contexto, no por ideología; el marco prioriza *dentro* de cada nivel, no sustituye la trayectoria de capacidad.

### La disciplina del ROI (MUST)

1. Todo ROI estimado se declara **referencial** — visible, sin asterisco escondido — hasta que exista línea base validada.
2. El **valor social** se separa del retorno financiero y se defiende en sus propios términos.
3. La **línea base se valida** antes de declarar retorno (protocolo de validación independiente).

### ¿Cómo usar este marco?

1. Diagnosticar primero (posición IRIS + posición MOTOR) — sin esto el portafolio no tiene ancla.
2. Inventariar con las tres dimensiones — lo que no se puede clasificar no está suficientemente definido.
3. Separar CU de SV, con referencias cruzadas completas.
4. Elegir estrategia por contexto (Citizen-First, City-First o mixta; decisión explícita del liderazgo, revisable, DUAL al frente).
5. Atacar el nivel actual + 1 (quick wins para momentum; sweet spot para tracción).
6. Declarar el ROI con honestidad.

---

## 9 · La Montaña — el itinerario

Responde la cuarta pregunta del camino: **¿por dónde subo?** Tesis: **lo que hay que construir es lo mismo para todas las organizaciones; lo que cambia es el orden, y el orden lo decide el dolor.** El itinerario no repite el diagnóstico: lo ordena, y recomienda un método para subir. IRIS y MOTOR fijan hasta qué altura se puede levantar hoy cada refugio, y sus reglas siguen valiendo adentro: en MOTOR cada nivel incluye los cimientos de los anteriores.

### Los cinco refugios (uno por pilar)

| Pilar | Refugio | ¿Qué queda en pie? | Se apoya en |
|---|---|---|---|
| Personas | **Delegación** | Cada persona delega en su alero | Wingworking · MOTOR 2→3 |
| Sistemas | **Fábrica** | Los agentes forjan, sin personas en la línea, las piezas con que trabajan | *La muerte del software como lo conocemos* · *AgencyDomains* |
| Datos | **Conocimiento** | La organización pregunta y un agente responde | Data Canon · IRIS 4→5 |
| Gobierno | **Coordinación** | Quién decide qué, y los compromisos | El Estado Mayor de *La Organización en Tiempo Real* |
| Procesos | **Mirador** | El trabajo real, a la vista | Wingmap, modo pasivo |

Un refugio es una capacidad que queda en pie, no un nivel de capacidad. En cada refugio se queda lo que se necesite, y en el primero, a fondo.

### Los cinco senderos (uno por dolor)

| Dolor | Recorrido | Carácter |
|---|---|---|
| «Todo se hace a mano» | Delegación → Fábrica → Conocimiento → Coordinación → Mirador | La rápida |
| «Nuestros sistemas se quedaron atrás» | Fábrica → Conocimiento → Coordinación → Mirador → Delegación | La ambiciosa |
| «Decidimos a ciegas» | Conocimiento → Coordinación → Mirador → Delegación → Fábrica | La prudente |
| «Nos pesa la burocracia» | Coordinación → Mirador → Delegación → Fábrica → Conocimiento | La radical |
| «Cada quien a su manera» | Mirador → Delegación → Fábrica → Conocimiento → Coordinación | La discreta |

**Escollos** (tramos difíciles, hipótesis de trabajo). *Personas*: delegar desde el primer día · permisos de cada alero · miedo al reemplazo · datos sucios. *Sistemas*: decidir qué se sigue comprando · especificar en vez de programar · confiar en lo que nadie leyó · convivir con el sistema viejo. *Datos*: inversión antes del primer valor · fuentes dispersas · un modelo común de datos. *Gobierno*: mandato del dueño · destino de cada gerente · registro de compromisos · la sombra. *Procesos*: consentimiento para observar. No pesan todos lo mismo: contarlos no alcanza para comparar dos senderos.

El sendero se elige **por contexto y no por ideología**; si la organización se reconoce en dos dolores, pesa el que más le duele a quien decide. Solo el sendero del gobierno empieza por mandato; lo que toca el trabajo de cada persona se despliega por modo. Quien sale delegando levanta el Mirador antes del campamento alto: se posterga, no se salta.

### El itinerario en seis puntos (recomendación de quien escribe, no regla del marco)

- **Diagnosticar primero**: IRIS y MOTOR dicen dónde está la organización; el itinerario no los reemplaza.
- **Subir por rebanadas**: un proceso de punta a punta por el sendero completo antes de abrir el siguiente, con un **modelo común de datos** desde la primera rebanada que toque el refugio Conocimiento.
- **El equipo**: todo sendero sale con el **taller** (una fábrica básica con personas en la línea) y la **Trust Infrastructure**. Al taller y a la Fábrica los separa la evidencia, no las herramientas. Desde el primer proyecto la organización suma **Recursos Énticos** (§10).
- **El campamento alto**: los cinco refugios en pie para al menos un proceso sostienen el **gemelo digital de la operación** (el DT Descriptivo de MOTOR, más cómo viaja el trabajo y quién puede tocar qué). Ese proceso está en el umbral del Nivel 4; la organización llega a ese nivel cuando lo mismo vale para su operación completa. La evidencia con que se abre la perilla se reúne en la sombra y se mira en el gemelo.
- **El último tramo es de autoridad delegada**: descansa en la regla de MOTOR, la autoridad se delega, no se transfiere (§4). Las decisiones se delegan en entias, de a una. Cuáles le pasa una persona a su propio alero lo decide ella, salvo las atribuciones indelegables o intransferibles de su cargo. Para las que delega la organización, el método recomienda la **sombra**. Tiene tres hitos: aprobar solo las excepciones, reordenar los cargos, y que las entias decidan dentro de sus atribuciones mientras las personas auditan. Avanza con evidencia, no con presupuesto.
- **La cumbre** es la organización en tiempo real plena (IRIS etapa 10). La autonomía llega hasta donde la fijan quienes gobiernan la organización.

### El método (recomendación de quien escribe)

**El método es recomendación de quien escribe (SHOULD), no regla del marco**, y sale de su experiencia, no de una medición. Tiene tres reglas, dos maneras de delegar y cinco pasos.

- **Las tres reglas**: (1) La persona decide y la entia ejecuta, desde el primer día; no se va de a poco, porque en la experiencia de quien escribe eso termina en abandono: la confianza sale de haber delegado. (2) Nadie hace sin estar habilitado: entrada propia, identidad con permisos y registro en cada sistema. (3) Un proceso completo a la vez, y cada puesto entra completo. Las tres descansan en una distinción: hacer no es decidir. El trabajo se delega desde el primer día. Las decisiones tienen otra regla. Cuáles le pasa una persona a su propio alero lo decide ella, salvo las atribuciones indelegables o intransferibles de su cargo. Las que la organización delega en entias pasan en el último tramo, una por una y con evidencia. Y lo que no se puede deshacer, como mover dinero o cerrar un contrato, lo ejecuta la entia cuando la persona lo autoriza, mientras no se le haya delegado también esa decisión.
- **Las dos maneras de delegar**: la **dupla**, para el trabajo de una persona, desde el primer día; la **sombra**, para el trabajo que pasa entero de personas a entias: la coordinación de un área, un sistema que reemplaza a otro, una decisión que la organización delega en una entia. Dónde se usa cada manera lo da el sendero que elige quien aplica el método, y no una regla general: quien sube por la Delegación empieza por la dupla; quien sube por la Coordinación empieza por la sombra. El método fija solo tres cosas:
  - Lo que una persona le pasa a su propio alero lo decide ella, salvo las atribuciones indelegables o intransferibles de su cargo. Ahí no hay sombra. Una atribución indelegable no la pasa la persona: si la organización quiere que la ejerza una entia, va por la sombra y decide quien dio la autoridad.
  - Donde se usa la sombra, evalúa alguien distinto de quien hace el trabajo observado, y decide quien tiene la autoridad.
  - Si un trabajo nace hecho por entias, no hay con quién comparar: se mide directamente cómo opera, y también ahí uno evalúa y otro decide.
- **¿Quién evalúa y quién decide en la sombra?** Evalúa Recursos Cognitivos —mientras esa área no exista, Recursos Énticos— y decide quien tiene la autoridad que se delega. Cuando se trata de una atribución indelegable de la misma persona que hace el trabajo, decide quien se la dio a ella: en la sombra nunca decide quien está siendo observado. El método no fija si las personas observadas saben que hay una sombra. Lo decide quien lo aplica.
- **¿Con qué vara se compara?** Depende de qué se traspasa. En un sistema que reemplaza a otro, como el que calcula la factura, el resultado tiene que ser el mismo, y toda diferencia se explica: o es un error del nuevo o lo era del viejo. En un trabajo o una decisión se compara el resultado, no el camino. En los dos casos la sombra muestra la comparación, y cuánto basta lo decide quien tiene la autoridad.
- **La evidencia** se mira en el gemelo digital de la operación, donde lo hay: la sombra la reúne, y el gemelo la muestra. Mientras no hay gemelo digital, la evidencia se mira en el registro que la propia sombra va llevando. Ese registro es el comienzo del gemelo.
- **¿Por qué una entia?** El método pide una entia y no se sostiene con un agente suelto. Lo que el alero vivió con su persona tiene que seguir siendo suyo aunque mañana corra sobre otro modelo, y la evidencia de la sombra tiene que quedar a nombre de alguien identificable. Las dos cosas piden una historia que no dependa de la herramienta. A un agente suelto no se le puede atribuir lo que hace, y no hay a quién delegarle una decisión.
- **Los cinco pasos**: Diagnosticar (D), Formar (F), Habilitar (H), Operar (O) y Medir (M). H va siempre antes que O, y se cierra midiendo. Orden por sendero: personas, D → F y H a la vez → O → M; sistemas, D → H → F → O → M; datos, D → H → O → F → M; gobierno, F → D → H → O → M; procesos, H → O → D → F → M. Donde F va después de O, el grupo que promueve el cambio se forma antes de H. Al medir se agrega un número a los del diagnóstico: cuánto trabajo se sigue haciendo a mano. La hipótesis de quien escribe es que, si a una persona le sube, está abandonando a su alero.

### Lo que no afirma

Nadie ha recorrido ningún sendero hasta la cumbre: órdenes, escollos y caracteres son hipótesis de trabajo. El método sale de la misma experiencia, y no de una medición. Falsadores: llegar al campamento alto sin alguno de los cinco refugios; que el orden no importe; que el último tramo resulte corto para quien llega con sus refugios en pie. Las correspondencias con IRIS y MOTOR son lecturas del itinerario, no afirmaciones de esos modelos. Que una organización entera pueda operar con agentes, dentro de las atribuciones que le fije quien la gobierna, es una posibilidad que el libro sostiene y un caso que todavía no ha visto.

---

## 10 · Glosario canónico (alfabético)

- **Agente suelto** — un agente sin identidad ni historia propias. Puede recordar y aprender, pero eso vive en su herramienta y en su modelo: si se cambian, es otro agente. Lo que hace no se le puede atribuir, y responde quien lo usa.
- **Agéntico** — mundo de agentes complementarios; interfaces persisten. Evolución incremental. Es el único sentido de "agéntico" en el libro; el sentido tecnológico-positivo se dice siempre *agentivo* (Wingmap: levantamiento agentivo, era agentiva, pre-agentivo).
- **Agentivo** — mundo donde los agentes reemplazan las interfaces; transformación fundamental. La tesis central del libro vive en este horizonte.
- **Agentic Infrastructure** — protocolos y servicios que permiten a múltiples agentes comunicarse, coordinarse y ejecutar autónomamente. Señal de la transición MOTOR 3→4.
- **Alero (o alera)** — la entia de una persona: trabaja con ella y recibe las tareas que ella le delega, con permisos y atribuciones que nunca exceden los suyos. En inglés, *wingman*. No se iguala a Botler, que es un runtime de *AgencyDomains*, ni a asistente, que es un rol. Lo define *La Organización en Tiempo Real*.
- **Asistente** — un rol: el del agente que ayuda a una persona o a un equipo en lo que le piden, sin hablar por ellos ante otros. No dice nada de cuánta autonomía tiene.
- **Atribuciones** — lo que una entia puede decidir sola, hasta dónde y en qué casos debe elevar la decisión. Se fijan como las de un cargo; con ellas quien gobierna la organización le pone techo a la autonomía. En *AgencyDomains*, primitiva de la arquitectura.
- **AURA** — Arquitectura Unificada de Referencia Agentiva: dos ejes diagnósticos (IRIS · MOTOR) + especificaciones de terreno (Data Canon · Wingmap) + marco de decisión (Casos de Uso) + itinerario (La Montaña). Diagnostica, ordena y recomienda un método. No recomienda productos, inversiones ni plazos.
- **Autopilot** — operación autónoma 24/7 con intervención humana solo en excepciones. Característica definitoria del Nivel 4 de MOTOR.
- **Autoridad del canon** — órgano central *delgado* que custodia el canon (semántica de reporte, reglas de supervivencia, política de calidad, calibración agentiva). Ratifica; no opera.
- **Autoridad delegada** — la autoridad con que una entia decide: se delega, no se transfiere; quien la delega puede revisarla y retirarla, y sigue respondiendo por lo que delegó; quien la recibe responde ante quien se la delegó; ante la ley y ante terceros responde hoy la organización y, por ella, personas. Es la de los Niveles 6 y 7 de MOTOR y el último tramo de La Montaña: ahí las decisiones se delegan en entias, de a una, y las que delega la organización, cada una después de su sombra.
- **BYOA (Bring Your Own Agent)** — patrón del Nivel 1 de MOTOR: cada empleado elige su herramienta de IA sin coordinación.
- **Campamento alto** — punto de La Montaña donde se juntan los cinco senderos: los cinco refugios en pie sostienen el gemelo digital de la operación. Ese proceso está en el umbral del Nivel 4 de MOTOR; la organización llega a ese nivel cuando lo mismo vale para su operación completa.
- **Canon (el)** — cuerpo central no discrecional al que todo se conforma: estándares adoptados + reglas de supervivencia + política de calidad. Ningún dominio puede redefinirlo.
- **Caso de Uso (CU)** — bloque atómico del portafolio: capacidad específica, acotada, reutilizable.
- **Chatbot** — un programa de IA que responde cuando le preguntan; si nadie le pregunta, no pasa nada. Un agente, además, actúa por su cuenta, recuerda y aprende.
- **Citizen / City / DUAL** — clasificación por beneficiario del impacto: audiencia externa / audiencia interna / ambas.
- **Coexistencia evolutiva** — cada etapa/nivel subsume al anterior; la infraestructura previa se vuelve cimiento mientras dura la transición, no un legado que se tira de golpe.
- **Copiloto** — el agente que asiste la manipulación que una persona hace en una aplicación.
- **Cumbre** — la organización en tiempo real plena (IRIS etapa 10).
- **Data Canon** — patrón de gobernanza de datos: Data Fabric + principios de gobernanza de Mesh anclados a un canon central; semántica adoptada de estándares; política de calidad de directorio; federación de conformidad por dominio.
- **Data Fabric** — capa de integración con metadatos activos, transformación inferida y capa semántica; el sostén técnico que la era agentiva potencia.
- **Data Mesh** — patrón de Dehghani (2019–2022): ownership por dominio, datos como producto, plataforma self-serve, gobierno federado. Data Canon no lo refuta: lo datea.
- **Digital Twin (DT)** — modelo digital sincronizado de un sistema, organización o ecosistema. Indicador transversal de capacidad en MOTOR: **Descriptivo** (N4) → **Predictivo/Prescriptivo** (N5) → **Organizacional** (N6) → **del Ecosistema** (N7). Nombra siempre un modelo de algo, nunca a un agente. El Descriptivo describe; los demás simulan.
- **Dupla** — una persona y su alero. Desde el primer día ella decide y él ejecuta; con los meses él trae la recomendación y ella elige. La juzga ella, porque trabaja con él.
- **El Salto Cuántico** — colapso del costo de la pregunta analítica de semanas a segundos. En IRIS, el salto 4→5: frontera entre fundamentos y organización en tiempo real.
- **Entia** (f.; pl. *entias*) — forma breve de *entidad de IA*; se pronuncia EN-tia y se escribe en minúscula. Un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. La palabra no afirma que piense, sienta ni sea persona. *Éntico* es el adjetivo de *entia* («lo humano y lo éntico»). No viene de *agéntico* ni es sinónimo de *agentivo*. La define *La Organización en Tiempo Real*.
- **Entidad de IA** — la forma completa de *entia*.
- **Era agentiva** — estado del arte en que sistemas de IA ejecutan autónomamente mapeo de esquemas, resolución de entidades, transformación y mantenimiento de pipelines a escala impracticable para equipos humanos.
- **Estándar-mosaico** — el estándar corporativo ensamblado: estándares externos por capa + modelo propio para el core que ningún cuerpo cubre.
- **Fábrica** — refugio de los sistemas: los agentes de la organización forjando, sin personas en la línea, las piezas con que trabajan. Vista desde la organización, una fábrica de software propia. No son las «fábricas de agentes» del modelo operativo.
- **Gemelo digital de la operación** — el modelo de la operación, sincronizado en tiempo real, que los agentes consultan como fuente de verdad: el DT Descriptivo de MOTOR más cómo viaja el trabajo y quién puede tocar qué. Nombra un modelo, nunca a un agente.
- **Grupos federados de conformidad** — red de grupos ligeros, uno por dominio/capa, ligados a su foro de estándares: triaje de brechas, enlace río arriba, modelado del dato propietario no agency-crítico.
- **Habilitar** — darle a una entia, en cada sistema que su trabajo usa, una entrada propia, una identidad con permisos que no exceden los de su persona y registro de lo que hace.
- **Hito** — cada una de las tres marcas del último tramo de La Montaña: aprobar solo las excepciones, reordenar los cargos, y que las entias decidan dentro de sus atribuciones mientras las personas auditan.
- **Inteligencia organizacional** — capacidad de transformar datos en conocimiento y acción de forma continua y autónoma (las cuatro capas de la Pirámide, no solo las dos primeras).
- **IRIS** — Modelo de Capacidad de Inteligencia Organizacional: 10 etapas, 5 niveles, eje SABER.
- **La Línea Nadella** — pregunta divisoria entre los mundos agéntico y agentivo: *¿sus empleados todavía abren aplicaciones para hacer su trabajo?*
- **La Montaña** — sexta especificación de AURA: el itinerario de cinco refugios, cinco senderos y una cumbre. El orden lo decide el dolor.
- **Latencia del grafo** — métrica de mantenimiento de Wingmap: distancia temporal entre el último evento observado relevante y la versión vigente del grafo.
- **Marketplace de Agentes** — ecosistema donde capacidades de agentes se adquieren o comercializan entre organizaciones. Señal de la transición MOTOR 4→5.
- **Medallion (Bronze/Silver/Gold)** — las tres zonas del lakehouse: crudos fieles · conformado al canon · productos materializados selectivos.
- **Moat** — ventaja competitiva sostenible; en MOTOR emerge en Nivel 5 con datos propietarios alimentando predicción.
- **MOTOR** — Modelo de Capacidad de Automatización Organizacional: 7 niveles, eje HACER.
- **Organización Autónoma** — agentes gestionan procesos y personas con métricas objetivas y simulación sobre el DT Organizacional. Señal de la transición MOTOR 5→6.
- **Organización en línea** — accede a información actualizada pero depende de humanos para interpretar y actuar.
- **Organización en tiempo real** — detecta, interpreta, decide y actúa de forma continua y autónoma, con gobernanza humana: las personas fijan las atribuciones de sus entias. Cada entia responde ante quien le delegó, y ante terceros responde hoy la organización y, por ella, personas. Empieza en la etapa 5 de IRIS y es plena en la 10; la plena es la cumbre de La Montaña.
- **Paso** — cada uno de los cinco del método de La Montaña: diagnosticar, formar, habilitar, operar y medir. Cada sendero los da en su orden.
- **Perilla** — cuánto decide hoy una entia, por debajo del techo que fijan quienes gobiernan la organización. Se puede cerrar cuando se quiera. Este libro recomienda abrirla con evidencia: decisión por decisión, con la que reúne la sombra.
- **Pirámide del Valor (de los Datos)** — DATOS → INFORMACIÓN → CONOCIMIENTO → ACCIÓN.
- **Problema de agencia** — (Jensen & Meckling, 1976) conflicto estructural: quien gestiona recursos ajenos tiende a presentar su gestión de la forma que más lo favorece. La crítica de gobierno a Data Mesh deriva de aquí.
- **Quick Win** — caso de uso con alta visibilidad, baja complejidad y ROI rápido (típicamente <6 meses); genera momentum en transiciones tempranas.
- **Recursos Cognitivos** — el área que responde por las capacidades de todos los que trabajan en la organización, personas y entias: de dónde vive cada paso del ciclo, en cada trabajo, y de que quien lo recibe pueda ejercerlo. Tiene dos lados, Recursos Humanos y Recursos Énticos, y es el órgano que evalúa en la sombra; mientras el área no existe, evalúa Recursos Énticos. No es una tarea de informática, que asegura que la entia corra y no dice si sabe hacer su trabajo. El gerente sigue respondiendo por el resultado de su área. «Recursos» nombra a la función, y no a quienes atiende. La define *La Organización en Tiempo Real*.
- **Recursos Énticos** — el lado de Recursos Cognitivos que atiende a las entias: selección, cargo, evaluación, cambio y baja. No les enseña el oficio: responde de que la entia que llega a un cargo pueda ejercerlo. Nace como un rol del primer proyecto, con el tiempo se vuelve permanente y trabaja en paralelo con Recursos Humanos.
- **Recursos Humanos** — el lado de las personas. Suyo, y solo suyo, es el sueldo, la salud, el descanso, la ley laboral y la vida fuera del trabajo.
- **Refugio** — capacidad que queda construida en un pilar: Delegación, Fábrica, Conocimiento, Coordinación, Mirador.
- **Reglas de supervivencia** — reglas pre-especificadas (parte del canon) que deciden qué valor prevalece en el registro dorado cuando varias fuentes discrepan.
- **Sendero** — el orden en que una organización recorre los refugios; lo decide su dolor.
- **Shadow AI** — uso no gestionado de IA sin gobernanza, compliance ni visibilidad. Estado definitorio del Nivel 1 de MOTOR.
- **Social Agentic** — ecosistema donde agentes de distintas organizaciones colaboran con identidades verificables. Señal de la transición MOTOR 6→7.
- **Solución de Valor (SV)** — configuración estratégica: CU integrados que resuelven un problema de negocio completo ante un decisor.
- **Sombra** — la manera de delegar un trabajo que pasa entero de personas a entias. Las personas lo siguen haciendo como siempre; las entias lo hacen en paralelo y sin efecto. Recursos Cognitivos compara los dos resultados y presenta la evidencia; decide el traspaso quien tiene la autoridad que se delega, y ese día pasa entero. Es la compuerta antes de retirar un trabajo humano, de reemplazar un sistema o de abrir la perilla.
- **Sweet Spot** — nivel de capacidad donde se maximiza el balance entre retorno, riesgo e inversión. A juicio de quien escribe, el Nivel 4 (Analyst) es el de mejor balance; MOTOR no lo mide. En el portafolio: el nivel actual + 1.
- **Taller** — el equipo con que sale cualquier sendero: una fábrica básica con personas en la línea, más la Trust Infrastructure.
- **Techo** — hasta dónde puede llegar la autonomía de las entias en una organización. Lo fijan quienes la gobiernan, por decisión.
- **Trust Infrastructure** — tecnologías de confianza (tokenización, anti-prompt injection, audit trails, compliance automático) que permiten usar IA gobernada y auditable. Señal de la transición MOTOR 1→2. (Término compartido con *AgencyDomains*, donde es el eje transversal de la arquitectura.)
- **Wingmap** — técnica de levantamiento agentivo: dos mapas vivos y conectados (proceso + flujo de información) reconstruidos desde rastros digitales, sin entrevistas.
- **Wingworking** — la manera de trabajar de una persona y su **alero** (*wingman*) (César Obach): la persona tiene las decisiones estratégicas y la validación, y el alero, la ejecución táctica delegada. Señal de la transición MOTOR 2→3 y modo activo de Wingmap.

---

## 11 · Relación con la trilogía

- ***La muerte del software como lo conocemos* — el punto de partida** (Libro I): por qué el software comprado deja de ser la respuesta, por qué el software pasa a ser el agente y qué lo vuelve adoptable — el sistema de la verdad. Tiene su propio manifiesto.
- ***La Organización en Tiempo Real* — el destino** (Libro II): cómo se ve el mundo cuando la transición quedó atrás, contado en sus cuatro caras — El salto cuántico · Postchat · El Estado Mayor · La guardia. Es dueño de «alero», «entia», «perilla» y «Recursos Cognitivos».
- ***AURA* — el camino** (este libro): dónde está parada la organización, qué trayectoria tiene por delante, en qué orden recorrerla y con qué herramientas. Es dueño de «dupla», «sombra», «Wingworking» y del método.
- ***AgencyDomains* — la arquitectura** (Libro IV, publicado en agencydomains.org): las primitivas, las capas, la Trust Infrastructure del destino. Tiene su propio manifiesto canónico para agentes; ante términos arquitectónicos (AgencyDomain, Botlet, Capability, Faceta, atribuciones como primitiva), ese manifiesto manda.

Regla de lectura cruzada: AURA diagnostica, ordena y recomienda un método; *La Organización en Tiempo Real* describe el destino y *AgencyDomains* especifica su arquitectura. Una organización que llega a la cumbre de La Montaña termina operando la arquitectura que *AgencyDomains* describe.

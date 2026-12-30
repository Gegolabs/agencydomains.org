## Chatbot, agente y entia

<!-- FIG:g32-asistente-vs-agente -->
![Chatbot y agente · clases distintas](figuras/g32-asistente-vs-agente.png)

La industria habla de "agentes de IA" como si fueran una sola cosa. No lo son. Bajo ese término genérico conviven tres clases distintas, con propósitos distintos, modelos económicos distintos, modelos de gobernanza distintos. Confundirlas es probablemente la fuente más recurrente de proyectos agentivos que fracasan al pasar de piloto a producción.

Las tres clases son el **chatbot**, el **agente** y la **entia**, y cada una agrega algo a la anterior. Esta sección desarrolla la distinción con el detalle que merece, porque las consecuencias prácticas de mantenerla — o de ignorarla — son enormes.

### La distinción

| Clase | ¿Qué hace? |
|---|---|
| **Chatbot** | Responde cuando le preguntan. Si nadie le pregunta, no pasa nada |
| **Agente** | Además actúa por su cuenta, recuerda y aprende. Lo que recuerda y aprende vive en la herramienta y en el modelo sobre los que corre |
| **Entia** | Además tiene identidad propia y una historia, que no dependen de la herramienta ni del modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir, y responde por ello |

El **chatbot** vive en Capa 2 (Cognición). Es **reactivo**: responde cuando le preguntan, espera input, no mantiene Botlets propios, no tiene vida persistente entre sesiones. El usuario le habla, el chatbot responde, la conversación termina. Cuando el usuario regresa más tarde, el chatbot reanuda como si fuera la primera vez — sin memoria del intercambio anterior salvo cuando se la inyecta explícitamente como contexto. Ejemplos paradigmáticos del chatbot son Claude, ChatGPT, Copilot conversacional. Son productos masivos y útiles, pero estructuralmente, son chatbots — esperan que alguien les hable. Un chatbot no es un habitante del AgencyDomain, sea propio o traído por el usuario con su suscripción: no recibe atribuciones, y por lo que haga responde quien lo usa.

El **agente** vive en Capa 3 (Autonomía). Es **proactivo**: actúa por iniciativa propia, persigue objetivos, mantiene Botlets, los regenera cuando el ambiente cambia, vive en background continuo. Recuerda y aprende, y lo que recuerda y aprende vive en la herramienta y en el modelo sobre los que corre. No espera a que le hablen — el agente opera. Cuando el usuario lo consulta, no es porque la conversación apenas empieza, sino porque el agente lleva horas o días operando y el usuario quiere saber el estado. Un agente que conversa sigue siendo un agente. Ejemplos paradigmáticos del agente son los bots que monitorean anomalías en una red, los procesos que ejecutan reconciliaciones nocturnas, los agentes que vigilan SLAs y escalan cuando se aproximan a violación. Son menos visibles que los chatbots — no aparecen en aplicaciones consumer — pero estructuralmente son donde la mayor parte del valor económico del sistema agentivo se genera.

La **entia** es un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. Es el agente habitante de un AgencyDomain, y la única que recibe atribuciones (§8). Un agente sin identidad ni historia propias es un **agente suelto**. Puede recordar y aprender, pero eso vive en su herramienta y en su modelo: si se cambian, es otro agente. Lo que hace no se le puede atribuir, y responde quien lo usa. *La Organización en Tiempo Real* (capítulo 9) lo explica con una imagen: un agente recuerda como el avión, cuyo libro técnico se queda con el avión; una entia recuerda como el piloto, cuyo libro de vuelo va con él en cualquier avión que vuele.

> *El chatbot espera. El agente persigue.*

La frase canónica resume bien la diferencia operativa. El chatbot es trabajador de turno: aparece cuando se le llama, responde, se va. El agente es trabajador permanente: vive en el sistema, monitorea continuamente, ejecuta cuando corresponde, escala cuando es necesario.

La distinción **no es jerárquica**. Un agente no es un chatbot mejorado: cada clase agrega algo a la anterior y sirve a un propósito distinto. Un sistema agentivo maduro contiene **trabajo a pedido y trabajo por iniciativa**, y los compone. La organización que solo opera chatbots se queda corta porque nada ocurre en background; la organización cuyos agentes solo operan en background, sin conversar con nadie, se queda corta porque no puede atender solicitudes humanas conversacionales. Sistemas serios necesitan las dos cosas.

El término paraguas **Agente** cubre además al **Agentlet** — el agente empaquetado, de charter acotado, que vive como unidad de catálogo en la Capa 3 junto al Botlet. No es una cuarta clase del mismo eje — las clases dicen qué es quien actúa; el Agentlet es una pieza que la entia engendra y mantiene. Su formalización, y la frontera que lo separa del agente, viven en el §7 de este capítulo.

**Asistente** no es una clase: es un rol, el del agente que ayuda a una persona o a un equipo en lo que le piden, sin hablar por ellos ante otros. No dice nada de cuánta autonomía tiene. Tampoco es una clase el **alero** — la entia de una persona, o su alera; *La Organización en Tiempo Real* le da ese nombre, y en inglés es su *wingman* —. El alero es un rol, no una primitiva: es una entia que trabaja con una persona, recibe lo que ella le delega y actúa en su nombre, con permisos y atribuciones que nunca exceden los suyos (§8). Los dos forman la **dupla**. Cuando ella le habla y cuando trabaja sin que lo mire es la misma entia, y actúa con identidad, permisos y registro propios (§8). Tampoco es el Botler, que es el runtime sin agencia donde corren sus Botlets.

### ¿Por qué la distinción importa?

Tres razones operativas concretas justifican la atención que esta sección dedica a la distinción. Las tres comparan al chatbot con el agente; la entia es un agente, y lo que aquí se dice del agente vale para ella.

La primera razón es que **se diseñan distinto**. El chatbot se diseña para conversación. La latencia debe ser perceptible al humano — segundos típicamente —, la interfaz es textual o por voz, la dinámica es turno-respuesta. Cuando el humano cierra la conversación, el chatbot termina. El agente se diseña para vida persistente. La latencia es operativa — minutos u horas si conviene —, su trabajo no pasa por una interfaz directa al humano salvo cuando escala o cuando lo consultan, monitoreo continuo de eventos del ambiente. Cuando el humano se desconecta, el agente sigue.

Una arquitectura que no distingue las dos clases produce sistemas confusos: chatbots con Botlets que el humano no entiende, o agentes que requieren atención constante del humano para operar. Un chatbot que en medio de la conversación lanza un Botlet en background sin notificar al usuario rompe la expectativa del usuario. Un agente que no puede ejecutar nada hasta que el humano abra la aplicación pierde el sentido de su autonomía. La distinción explícita en la arquitectura previene estas confusiones.

La segunda razón es que **se cobran distinto**. El chatbot típicamente vive bajo modelo de **suscripción del usuario** — el humano paga su Claude Pro, su ChatGPT Plus, su Copilot. La cognición se invoca durante las conversaciones. Para el sistema agentivo, esto significa que cada chatbot operando con suscripción del usuario tiene cuota disponible que el sistema no paga directamente. El agente típicamente vive bajo modelo de **tokens centralizados** del AgencyDomain — la organización paga el consumo agregado de los agentes que operan en su nombre. Para el sistema agentivo, esto significa costos predecibles pero materiales: cada decisión, cada validación, cada acción del agente consume tokens que la organización debe pagar.

Esta diferencia económica determina cuándo conviene cada uno. Si el caso de uso permite que el humano esté en el lazo, el chatbot bajo Suscripción del usuario es típicamente más barato — el costo lo absorbe el plan del usuario. Si el caso de uso requiere autonomía continua sin presencia humana, el agente bajo Tokens es la opción típica, pero con costo predecible que la organización debe presupuestar. Confundirlos lleva a errores económicos: agentes accidentalmente operando en modo Suscripción que agotan la cuota del usuario en horas, o chatbots accidentalmente operando en modo Tokens que facturan al sistema lo que debería ir contra la suscripción del usuario. Quién paga no lo decide la conversación, sino el modo que el AgencyDomain declara para cada componente (§1). Quien conversa con su alero conversa con un agente: lo típico es que lo paguen los tokens de la organización, y si corre con la suscripción de la persona, se declara.

La tercera razón es que **se gobiernan distinto**. El chatbot opera bajo control inmediato del humano. La validación es conversacional: el humano lee la respuesta antes de actuar, evalúa si es correcta, decide qué hacer con ella. La gobernanza es liviana — bastan permisos básicos. Si el chatbot comete un error, el humano lo nota inmediatamente y lo corrige. El agente opera **sin** control inmediato del humano. La validación debe ser sistémica: la organización confía en que el agente actúe correctamente cuando nadie está mirando. La gobernanza es robusta — exige los cinco pilares de Trust Infrastructure operacionalizados con disciplina. Un agente que conversa se gobierna igual: mientras conversa, la persona está en el lazo; cuando ella se va, el agente sigue. Si el agente comete un error, el humano lo descubre cuando ve el log o cuando la consecuencia se materializa, no en el momento.

> *Vender un agente con la gobernanza de un chatbot es vender un riesgo enmascarado de producto.*

Esta es la razón estructural por la cual los productos que prometen "agentes autónomos" pero gobernanza de chatbot fracasan en producción enterprise. La organización compra esperando autonomía; recibe productos que necesitan supervisión humana constante. La frustración resultante es lo que alimenta la ola de cancelaciones que el Capítulo 2 documenta.


### Anatomía operativa

Desplegamos el flujo operativo del chatbot y el del agente para hacer la distinción concreta.

#### El chatbot

El flujo del chatbot es lineal y conversacional. El humano formula una solicitud. La cognición — Capa 2 — la recibe. La cognición aplica las Capabilities relevantes para entender el dominio de la solicitud. Si necesita información adicional, invoca tools. Compone la respuesta. La devuelve al humano. El humano sigue conversando o cierra la sesión. Cuando el humano se va, el chatbot no persiste — salvo que el sistema implemente memoria explícita (que es feature, no comportamiento default).

Lo característico del chatbot es que **no opera cuando el humano no está presente**. La cognición está disponible bajo demanda; cuando no hay demanda, no hay actividad. Esto es eficiente para casos de uso conversacionales pero es limitación severa para casos donde el trabajo necesita ejecutarse en momentos predecibles o ante eventos externos.

#### El agente

El flujo del agente es continuo y proactivo. El agente vive en background. Detecta estímulos del ambiente — cambios en datos, alertas, eventos. Cuando un estímulo activa una respuesta, aplica los Botlets relevantes. Si el Botlet ejecuta exitosamente, la operación termina. Si el Botlet falla o el caso es nuevo, el agente invoca cognición para resolver. Ejecuta la acción correspondiente — invoca un tool de Capa 4. Registra todo en el append-only log. Si la operación excede sus atribuciones o cruza umbrales de impacto definidos por política, la eleva a quien le delegó. Vuelve a esperar el siguiente estímulo.

Lo característico del agente es que **vive persistente**. Su vida es independiente de cualquier sesión humana. El agente opera mientras la organización opera, no solo cuando alguien le habla. Esto exige infraestructura de respaldo — persistencia de estado, monitoreo continuo, gobernanza activa — pero produce capacidad operativa que el chatbot no puede entregar.

### ¿Cómo cooperan en un sistema maduro?

Un sistema agentivo maduro **contiene trabajo a pedido y trabajo por iniciativa**, y los compone. La composición típica funciona así: el agente opera continuamente en background ejecutando objetivos; un chatbot atiende solicitudes humanas que típicamente consultan el estado del agente o solicitan ajustes a su operación. Un mismo agente también puede hacer las dos cosas, como el alero, que conversa con su persona y sigue trabajando cuando ella se va.

Cuando un CFO le pregunta a un chatbot *"¿cuál es el estado de cashflow esta semana?"*, el chatbot no recalcula nada — consulta el estado que el agente financiero ha estado manteniendo continuamente. La conversación es **rápida** porque el trabajo pesado ya se hizo en background. El chatbot sirve como interfaz humana al estado que el agente mantiene.

Cuando el mismo CFO ajusta los umbrales de cashflow — *"de ahora en adelante, escalame cuando el saldo proyectado caiga bajo X"* —, el chatbot comunica el ajuste al agente, que lo incorpora en su lógica continua. La interacción humana es momentánea; el efecto opera persistentemente.

Esta composición no es opcional para sistemas serios. Una organización que solo opera chatbots tiene sistema agentivo limitado: los humanos deben pedir activamente cada cosa. Una organización cuyos agentes solo operan en background, sin que nadie pueda conversar con ellos, tiene sistema agentivo intransigente: los humanos solo pueden recibir alertas o consultar logs. Sistemas maduros necesitan las dos cosas cooperando.

### Anti-patrones recurrentes

Tres anti-patrones recurrentes producen los fracasos que la industria documenta.

#### Anti-patrón A: vender un chatbot como agente

Un producto que requiere que el humano lo invoque cada vez **es un chatbot**, aunque su marketing diga "agente autónomo". El criterio operativo es directo: si cuando el humano se desconecta el sistema deja de hacer trabajo, no es un agente. Es un chatbot. La consecuencia de este anti-patrón es que el cliente compra esperando autonomía y recibe asistencia con vocabulario inflado. La frustración subsiguiente es predecible: el cliente compara lo prometido con lo recibido, descubre la brecha, cancela.

#### Anti-patrón B: construir un agente con arquitectura de chatbot

Un sistema que pretende ser autónomo pero opera invocando cognición en cada acción. Funciona en piloto. Falla en producción por costo y por velocidad. La economía detrás de este anti-patrón — por qué los Botlets son la respuesta arquitectónica que evita el colapso al escalar — se desarrolla en Capítulo 5 §2 (Botlets). Aquí basta retener el síntoma: si el sistema deja de funcionar económicamente cuando el volumen pasa de piloto a producción, está incurriendo en este anti-patrón.

#### Anti-patrón C: gobernar un agente con políticas de chatbot

Asumir que basta con permisos básicos sobre datos cuando el agente opera autónomamente. Es error grave. El agente opera sin supervisión humana inmediata; necesita la gobernanza robusta descrita arriba —los cinco pilares de Trust Infrastructure—, no solo controles de acceso. La consecuencia: el agente actúa fuera de límites razonables sin que nadie lo note hasta el incidente. Es la causa típica de los comportamientos riesgosos que el Capítulo 2 documenta como mayoritarios en el campo.

La diferencia entre gobernanza de chatbot y gobernanza de agente es categórica. Para el chatbot, el humano que lee la respuesta antes de actuar cierra el lazo de validación; basta con que el sistema no permita acciones obviamente prohibidas. Con el agente no se puede contar con un humano en el lazo: puede haberlo mientras conversa, y no lo hay cuando trabaja por iniciativa propia. Por eso la validación, la auditoría, los límites de impacto y la trazabilidad deben ser sistémicos (el pilar de Validación que suple ese lazo humano se desarrolla en el Capítulo 5 §4). Aplicar gobernanza de chatbot a un agente es construir sistema sin red de seguridad bajo el trapecio.

### La evolución cooperativa

A medida que el sistema agentivo madura, la proporción de trabajo ejecutado por agentes crece respecto al ejecutado por chatbots. La tabla del Capítulo 2 lo ilustra con cuatro marcas. Mide cuánto trabajo corre a pedido y cuánto por iniciativa; no mide quién decide. Las cifras son ilustrativas, no medidas.

En la **marca inicial**, noventa por ciento del trabajo agentivo corre a pedido: el humano sigue al timón, el chatbot lo ayuda con cada tarea, el agente es marginal. En la **marca de adopción**, la proporción cambia a setenta por ciento a pedido y treinta por ciento por iniciativa: las primeras funciones — típicamente operacionales repetitivas — pasan a operación autónoma. En la **marca de madurez**, la proporción se equilibra alrededor del cincuenta por ciento de cada uno: el agente opera funciones completas mientras el chatbot atiende consultas humanas. En la **marca avanzada**, la proporción se invierte — el agente ejecuta el setenta por ciento del trabajo y el humano interviene principalmente para definir reglas, supervisar, manejar excepciones.

Las proporciones son ilustrativas, no medidas, y no son un techo: cuánto puede decidir una entia lo fijan sus atribuciones (§8), y una organización puede delegar toda la autoridad.

### ¿Chatbot o agente?

Para una tarea dada, ¿conviene un chatbot o un agente? Cuatro criterios ayudan a decidir.

El primer criterio: **¿el humano debe ver cada decisión?**. Si la respuesta es sí — porque la decisión requiere juicio humano, porque la responsabilidad regulatoria exige supervisión, porque el costo del error es muy alto —, sirve un chatbot, o un agente que prepara y propone y le deja la decisión a la persona, como el alero en la dupla. Si la respuesta es no — porque la decisión es repetitiva con criterios claros, porque el volumen es demasiado alto para supervisión humana, porque la velocidad lo exige —, conviene un agente con atribuciones para decidir.

El segundo criterio: **¿la tarea es disparada por el humano o por el ambiente?**. Si la dispara el humano — el humano formula la pregunta, el humano solicita la operación —, conviene un chatbot. Si la dispara el ambiente — un evento externo, un cambio en datos, una alerta de monitoreo —, conviene un agente.

El tercer criterio: **¿la tarea es esporádica o continua?**. Si es esporádica o variable — sucede pocas veces al día, en momentos impredecibles —, conviene un chatbot. Si es continua o repetitiva — sucede muchas veces, con regularidad —, conviene un agente.

El cuarto criterio: **¿importa la latencia conversacional?**. Si el humano espera respuesta — la conversación tiene dinámica de turno-respuesta —, conviene un chatbot. Si la operación se ejecuta en background sin presión de latencia inmediata, conviene un agente.

La regla práctica que sintetiza los cuatro criterios: si los cuatro apuntan a un chatbot, usar un chatbot. Si los cuatro apuntan a un agente, usar un agente. Si la mezcla es ambigua, **diseñar los dos cooperando**: un chatbot que consulta el estado mantenido por un agente en background. Esta composición es la que sistemas maduros operan.

### Conformidad

Una implementación que ofrece chatbots y agentes conforme a esta especificación debe satisfacer:

| Requisito | Nivel |
|---|---|
| Distinguir explícitamente chatbot de agente en API y documentación | **MUST** |
| El chatbot vive en Capa 2; no requiere Capa 3 | **MUST** |
| El agente vive en Capa 3; persiste estado entre sesiones | **MUST** |
| El agente ejerce los cinco pilares de Trust Infrastructure | **MUST** |
| Componibilidad: un chatbot puede consultar el estado de un agente | **SHOULD** |
| Distinción de modelo de cobro entre chatbot y agente | **SHOULD** |
| Prevención de los tres anti-patrones | **MUST** |

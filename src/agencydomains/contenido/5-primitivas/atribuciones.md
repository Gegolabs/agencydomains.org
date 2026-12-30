## Atribuciones

Toda organización con más de un puñado de personas tiene, escrita o no, una matriz de atribuciones. El tesorero aprueba pagos hasta cierto monto; por encima, firma el gerente de finanzas; por encima de él, el gerente general; y lo que excede al gerente general va al directorio. Nadie firma más allá de su límite. Quien delegó una facultad puede recortarla o retirarla cuando quiera. Cada uno responde ante quien le dio la suya, y ante un juez, un banco o un cliente la organización la representan personas con nombre, que responden por lo que se hizo en su nombre. Ningún auditor serio empieza por otra parte: antes de mirar una transacción pregunta quién tenía atribución para autorizarla.

Las organizaciones resolvieron hace mucho cómo se gobierna el juicio de otro. No lo hicieron previendo cada decisión, sino fijando un margen dentro del cual se confía en quien decide, y un camino para lo que se sale de ese margen. Los agentes que este libro describe juzgan: interpretan, deciden, actúan. Lo natural es gobernarlos con el mismo mecanismo.

Las piezas de gobierno que este capítulo ya presentó responden preguntas precisas. Las políticas dicen qué reglas rigen; CRUDLEX, qué operaciones puede ejecutar el agente sobre qué recursos; la aprobación, qué se detiene antes de ejecutarse; la validación, si lo que el agente va a hacer es correcto. Ninguna responde de quién es la autoridad con que el agente decide, hasta dónde se la dieron, ante quién responde el agente y quién responde por él ante terceros. Cuando un agente delega en otro agente — el orquestador que reparte trabajo entre especialistas, el agente que gerencia una operación entera con los agentes que necesita —, esas preguntas dejan de ser de contexto y pasan a ser de arquitectura.

Esta sección formaliza las **Atribuciones** como **novena primitiva canónica**: lo que una **entia** —una entidad de IA— puede decidir por delegación.

> *La autoridad se delega, no se transfiere.*

### Definición

Las **atribuciones** de una entia son lo que puede decidir por delegación: qué decide sola, hasta dónde, en qué casos eleva la decisión y a quién. Se fijan como las de un cargo. No prevén cada caso: dan el margen dentro del cual se confía en el juicio de quien decide.

Las atribuciones tienen una condición previa. Solo las recibe, y solo carga una responsabilidad, un agente habitante con identidad propia, estado persistente e historia: lo que lo distingue de cualquier otro y lo hace el mismo mañana que hoy. La historia se abre con el aprovisionamiento: su primer asiento es el acto que lo creó y le delegó sus atribuciones. A ese agente la serie lo llama **entidad de IA** o, en su forma breve, **entia**. Tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo: por eso sigue siendo la misma si cambian. A una entia se le puede asignar una responsabilidad porque se sabe quién es, qué se le encargó y qué hizo, y porque lo que hizo tiene consecuencia para ella: se le reducen las atribuciones, se la reasigna o se le da de baja en el cargo, y eso queda en su historia. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. A un agente suelto, sin identidad ni historia propias, no se le asigna ninguna: puede recordar y aprender, pero eso vive en su herramienta y en su modelo, y por lo que hace responde quien lo usa. Tampoco a una pieza de catálogo, sea Botlet o Agentlet: por ella responde la entia que la engendró o la adoptó. El capítulo 9 de *La Organización en Tiempo Real* desarrolla qué es una entia y cómo se organiza su responsabilidad.

Cinco propiedades definen las atribuciones conformes.

La primera es que **tienen origen**. Toda atribución nombra a quien la delegó — una persona o una entia —, y ningún agente opera con atribuciones anónimas o implícitas en su código.

La segunda es que **forman cadena**. Quien delegó en un agente pudo haber recibido a su vez lo que delega, y la cadena sube eslabón por eslabón hasta quien gobierna la organización. Un agente sin cadena hasta ese origen no tiene atribuciones: tiene acceso.

La tercera es que **son monótonas**: nadie delega más de lo que recibió. Lo que un eslabón puede decidir es, a lo sumo, lo que puede decidir el anterior.

La cuarta es que **son revocables**. Como la autoridad se delega y no se transfiere, quien la delegó la conserva: puede revisar lo que se hizo con ella, limitarla o retirarla, cuando quiera.

La quinta es que **nombran a quien responde ante terceros**. Dentro de la cadena, cada agente responde ante quien le delegó por lo que recibió. Ante la ley, ante los clientes y ante el regulador responde hoy la organización y, por ella, personas: las que la gobiernan o las que ellas nombran. La cadena las nombra.

### ¿De dónde vienen? — quien gobierna la organización

Toda cadena de atribuciones empieza en el mismo lugar: en **quien gobierna la organización**, es decir, sus dueños y, por ellos, su directorio. En el modelo del AgencyDomain ese origen tiene sede: las **políticas raíz** del componente Identity, las que ningún agente puede contravenir (§1). Quien gobierna fija en ellas el techo de todas las atribuciones del espacio, y nombra a las personas que responden ante terceros.

La autonomía de un agente no tiene techo propio. Tiene el que le fija quien gobierna la organización. Nada en la naturaleza de un agente limita lo que puede decidir u operar, y por eso la spec admite que se delegue **toda la autoridad**: una organización puede hacer que sus agentes decidan solo lo rutinario, o que uno de ellos la gerencie entera. La arquitectura es la misma en los dos casos; lo que cambia son las atribuciones. Delegar no descarga a quien delega: sigue respondiendo por lo que delegó.

Techo y ritmo son cosas distintas. El techo lo fija quien gobierna. El ritmo al que se abre lo fija la evidencia: la junta y la presenta quien evalúa a las entias —la función que la serie propone para eso es Recursos Cognitivos (*La Organización en Tiempo Real*, capítulo 9)—, y decide abrir quien tiene la autoridad que se delega, porque nadie delega lo que no es suyo. Ninguno se salta al otro. Una organización que nace hoy puede darse desde el primer día el techo más alto; llegar a ejercerlo le toma lo que la evidencia tarde.

### La cadena de delegación

<!-- FIG:g53-cadena-atribuciones -->
![Atribuciones · la cadena de delegación](figuras/g53-cadena-atribuciones.png)

La cadena más corta tiene un eslabón: una persona que delega en su **alero**, la entia que trabaja con ella, el trabajo que ella misma haría. Es la **dupla**. Las atribuciones del alero nunca exceden las de su persona.

La más larga recorre una organización entera. Quien gobierna una organización nombra gerente general a una entia y le fija sus atribuciones: operar la organización completa. Esa entia delega a su vez en otras — una lleva las finanzas, otra la operación, otra la relación con los clientes —, cada una con atribuciones que no exceden las de quien se las dio, y cada una puede delegar parte de lo suyo en entias más especializadas. El directorio hace lo que hace todo directorio: fija el mandato, pide cuentas, audita, y puede cambiar las atribuciones del gerente o retirárselas.

Cada eslabón de la cadena es un acto de delegación con seis datos: quién delega, en quién, qué alcance le da, por cuánto tiempo, a quién se eleva lo que exceda ese alcance, y qué persona responde ante terceros. Los seis se declaran — con el mismo formato declarativo que las políticas del Capítulo 8 — y cada acto de delegación, cada cambio y cada retiro quedan en el append-only log y en el registro de IA del espacio. De ese registro sale, para cualquier acción, la cadena completa: qué agente actuó, con qué atribuciones, recibidas de quién, hasta quien gobierna la organización, en el origen.

Delegar es, a su vez, una atribución. Un agente solo delega si las suyas se lo permiten, y solo dentro de ellas. Lo mismo vale para pedir agentes nuevos: un agente cuyas atribuciones lo permiten puede pedir al AgencyDomain que aprovisione los que necesita, y el agente nuevo nace con las atribuciones que le delega quien lo pidió (§1, ciclo de vida).

Encima de un agente, entonces, no está necesariamente una persona: está **quien le delegó**. En el origen de toda cadena está quien gobierna la organización: hoy, personas.

### Nadie delega más de lo que recibió

La regla ya rige en este libro para dos de sus piezas, y el Capítulo 8 la enuncia para cada una. Para los permisos: en CRUDLEX, «el agente no puede exceder los permisos de quien lo invoca», y el permiso efectivo es la intersección de las dimensiones de usuario, agente y contexto. Para las políticas: la del agente «**hereda** las restricciones de las superiores y solo puede **agregar** restricciones, no removerlas» — la composición jerárquica con monotonía descendente.

Las atribuciones extienden la misma regla a la cadena entera. Las atribuciones efectivas de un eslabón son la intersección de las suyas con las de cada eslabón anterior, hasta las políticas raíz. Un agente que recibió la facultad de aprobar pagos hasta cien mil puede delegar en otro la de aprobar hasta cincuenta mil; no la de aprobar hasta doscientos mil, aunque su declaración lo intente.

La intersección se evalúa cuando el agente va a actuar, no cuando se le delegó: es la misma propiedad de **política antes de ejecución** que la Capa 4 exige. De ahí sale una consecuencia práctica: cuando un eslabón superior pierde atribuciones, todos los que dependen de él las pierden en la acción siguiente, sin que nadie toque su configuración.

### El retiro

Quien delegó puede limitar o retirar lo que delegó en cualquier momento. El retiro se ejecuta como cualquier cambio de política: sin redeploy, con efecto en la evaluación siguiente, y queda en el append-only log con la identidad de quien lo hizo. Por la intersección, alcanza a toda la rama que dependía de lo retirado.

Lo ya hecho no se deshace por retirar la atribución con que se hizo: queda registrado, con la atribución que lo cubría en ese momento, y se corrige — si hay que corregirlo — como se corrige cualquier operación, con su reversa o su compensación.

Retirar atribuciones no es retirar al agente. Un agente sin atribuciones sigue existiendo, con su identidad, su estado y su historia, y puede recibir otras. El retiro del agente es su decommissioning (§1), que cierra su ciclo de vida.

### ¿Quién responde ante quién?

Delegar no descarga a quien delega. Quien delegó sigue respondiendo por lo que delegó, y quien recibió responde ante quien le delegó por lo que recibió, aunque reparta el trabajo entre otros agentes o lo resuelva con sus Lets.

**Dentro de la cadena**, cada eslabón responde ante quien le delegó. El agente de finanzas responde ante el gerente general que le delegó; el gerente general, ante el directorio. Responder exige rendir cuentas: que quien delegó pueda ver qué se hizo con lo que delegó. El registro se consulta por rama — todo lo hecho con atribuciones que salen de un eslabón —, y los dashboards de gobernanza del pilar de Transparencia muestran a cada delegante lo que hacen sus delegados. Lo que ahí se ve tiene consecuencia para la entia: quien le delegó le amplía, le recorta o le retira las atribuciones, y eso queda en su historia. La evidencia la junta quien evalúa a las entias (en la serie, Recursos Cognitivos); amplía, recorta o retira quien delegó.

**Ante terceros** — la ley, los clientes, el regulador — responde hoy la organización y, por ella, personas: las que la gobiernan o las que ellas nombran. Es el estado actual de la ley. Por eso toda cadena nombra a la persona que responde ante terceros, y el identity tagging de cada acción permite llegar a ella. La spec no fija quién representa legalmente a una organización: eso lo exige cada país, y la representación queda en las personas que la ley designe.

Cuando un caso excede las atribuciones de un agente, el agente lo **eleva** a quien le delegó. Si quien le delegó es un agente, decide dentro de sus propias atribuciones o eleva a su vez. La elevación termina, a lo sumo, en quien gobierna la organización. Cuando quien debe autorizar es una persona, la elevación toma la forma del protocolo de aprobación humana del Capítulo 8; cuando las atribuciones designan como aprobador al agente que delegó, el protocolo es el mismo, con la identidad de ese agente.

### Atribuciones frente a las piezas que ya gobiernan al agente

Las atribuciones no son una sexta categoría de políticas, ni un nivel más de CRUDLEX. Son el acto de delegación del que esas piezas toman su origen. Se expresan con lo que el canon ya tiene — la política específica del agente, su nivel CRUDLEX, sus disparadores de aprobación — y agregan lo que esas piezas no llevan: de quién vienen, por qué cadena, hasta cuándo, a quién se eleva lo que exceden, ante quién responde el agente y quién responde ante terceros.

| Pieza | ¿Qué pregunta responde? | ¿De quién es? |
|---|---|---|
| **Políticas** | ¿Qué reglas rigen para todo el que opera en la organización? | De la organización. Rigen para agentes y personas por igual |
| **CRUDLEX** | ¿Qué operaciones puede ejecutar el agente, sobre qué recursos? | Del sistema de permisos, por usuario, agente y contexto |
| **Aprobación** | ¿Qué operación se detiene hasta que alguien la autorice? | Del protocolo; el aprobador lo fijan las atribuciones |
| **Validación** | ¿Es correcto lo que el agente está a punto de hacer o decir? | Del pilar 3 de la Trust Infrastructure |
| **Charter** | ¿Qué tarea fija ejecuta una pieza de catálogo? | Del Agentlet; se lo fija el agente que lo engendra |
| **Atribuciones** | ¿Le corresponde decidirlo, por delegación de quién, ante quién responde y quién responde ante terceros? | Del agente, por delegación de quien se las dio |

Dos distinciones merecen una línea cada una. **Un permiso habilita; una atribución faculta.** Un agente puede tener permiso de Execute sobre una transferencia bancaria y atribución para decidirla solo hasta cierto monto; por encima, la transferencia sigue siendo ejecutable, pero ya no le corresponde decidirla. **Validar no es autorizar.** Una decisión puede estar dentro de las atribuciones del agente y ser incorrecta — la validación la detiene —, o ser correcta y exceder sus atribuciones — la elevación la detiene —. Las dos compuertas se pasan antes de actuar.

Con las otras primitivas la relación es directa. **El Agente tiene agenda y atribuciones; el Agentlet tiene charter.** El agente que engendra un Agentlet le fija un charter que cabe dentro de sus propias atribuciones, y el Agentlet no recibe atribuciones ni las delega: ejecuta dentro de las de su agente. **El Botler no tiene atribuciones**, porque no tiene agencia: hospeda y ejecuta los Lets del agente, y lo que esos Lets hacen lo hacen con las atribuciones del agente que los engendró. Entre el contexto genérico que el Botler entrega a cada Let — identidad, catálogo de Capabilities, políticas del AgencyDomain — viajan también esas atribuciones. **Conversar y trabajar por iniciativa propia** son dos maneras de operar de un mismo agente habitante, y sus atribuciones son las mismas en las dos: las sostienen su identidad, su estado persistente y su historia, que no dependen de la sesión. En la primera la persona que conversa está en el lazo, en la segunda no, y por eso lo que el agente decide cuando trabaja por iniciativa propia se declara con más cuidado.

### Atribuciones y la Trust Infrastructure

Las atribuciones atraviesan los cinco pilares.

En **Gobernanza** son la respuesta a la pregunta del pilar — ¿quién decide qué puede hacer el agente, bajo qué condiciones? —: quien gobierna la organización y, por delegación, cada eslabón de la cadena. El registro de IA las inventaría.

En **Auditoría**, el append-only log registra cada acto de delegación, cada cambio y cada retiro, y cada acción lleva la cadena de la que salen las atribuciones con que se ejecutó y la persona que responde ante terceros. El lineage de una decisión incluye así, además del razonamiento, la autoridad con que se tomó.

En **Validación**, nada cambia: la validación verifica lo que el agente va a hacer, dentro o fuera de sus atribuciones. Las dos compuertas se suman.

En **Resiliencia**, el agente sigue siendo el fallback de sus Lets, y encima del agente está quien le delegó. Lo que la cognición no resuelve, o lo que excede las atribuciones, se eleva por la cadena, y el proceso no se detiene: espera la decisión que le corresponde a otro eslabón.

En **Transparencia**, los dashboards de gobernanza muestran la cadena: quién delegó qué en quién, qué se hizo con ello, dónde se elevó un caso. Es lo que permite a cada eslabón rendir cuentas, y a quien delegó ampliar o recortar lo que delegó, con la evidencia que le presenta quien evalúa a las entias.

### Conformidad

Una implementación conforme a esta especificación debe satisfacer, para las atribuciones:

| Requisito | Nivel |
|---|---|
| Todo agente habitante opera con atribuciones declaradas, no implícitas en código | **MUST** |
| Solo recibe atribuciones un agente habitante con identidad propia, estado persistente e historia registrada desde su aprovisionamiento (una entidad de IA, una entia); Botlets, Agentlets y Botler no las reciben | **MUST** |
| Toda atribución nombra a quien la delegó, persona o entia | **MUST** |
| Cadena trazable desde cada atribución hasta quien gobierna la organización, cuyo techo vive en las políticas raíz | **MUST** |
| Monotonía de la cadena: las atribuciones efectivas son la intersección con las de cada eslabón anterior | **MUST** |
| Evaluación de las atribuciones antes de ejecutar, junto con políticas y CRUDLEX | **MUST** |
| Delegar exige la atribución de delegar | **MUST** |
| Retiro y limitación sin redeploy, con efecto en la evaluación siguiente y alcance a toda la rama | **MUST** |
| Elevación a quien delegó de todo caso que exceda las atribuciones | **MUST** |
| Cada acto de delegación, cambio y retiro en el append-only log; la cadena en cada traza de acción | **MUST** |
| Una persona que responde ante terceros, nombrada en cada cadena y alcanzable desde el identity tagging | **MUST** |
| Registro de IA con quién delegó en cada agente y qué persona responde ante terceros | **MUST** |
| Distinción explícita entre atribuciones, políticas, permisos y charter en API y documentación | **MUST** |
| Consulta del registro por rama, para la rendición de cuentas de cada eslabón | **SHOULD** |
| Dashboards de gobernanza que muestren la cadena de delegación | **SHOULD** |
| Aprovisionamiento de agentes pedido por un agente dentro de sus atribuciones | **MAY** |

### Frontera de evolución

Tres áreas de las atribuciones están en evolución activa.

La **cadena entre AgencyDomains** es la primera. Una cadena puede cruzar de un AgencyDomain a otro — entre dos espacios de la misma organización, o entre organizaciones —, y entonces viaja sobre la federación, que es trabajo abierto (§1). La spec ya fija que, ante políticas contradictorias, la prioridad es del AgencyDomain receptor; cómo se reconoce en el receptor una atribución delegada en el emisor, y cómo responde un eslabón a través de la frontera, son preguntas sin respuesta general en esta versión.

La **apertura por evidencia** es la segunda. El ritmo al que se abren las atribuciones lo fija la evidencia de cómo decide cada entia; qué medidas la componen sigue abierto. El trust scoring de agentes (§4, frontera de evolución) puede llegar a ser parte de esa evidencia; no la reemplaza ni decide. El camino que la serie recomienda es la **sombra** (*AURA*, «La Montaña»): que las personas sigan decidiendo como siempre y la entia prepare en paralelo lo que habría decidido, sin efecto; que alguien distinto de quien hace ese trabajo compare y presente la evidencia (en la serie, Recursos Cognitivos); que decida el traspaso quien tiene la autoridad que se delega; y que el día que se decida, el trabajo pase entero. Dónde se usa la sombra lo da el sendero que elige quien aplica el método. Lo que una persona le pasa a su propio alero lo decide ella, y ahí no hay sombra, salvo las atribuciones indelegables de su cargo: si la organización quiere que las ejerza una entia, van por la sombra y decide quien dio la autoridad.

La **representación ante la ley** es la tercera, y no es de la arquitectura. Qué persona puede representar a una organización, y qué actos de un agente obligan a la organización frente a terceros, lo fija cada jurisdicción. La spec exige que la cadena nombre a quien responde; no decide quién puede serlo.

---

Con las Atribuciones cierra el elenco de construcciones formales de este capítulo — **nueve primitivas canónicas**: AgencyDomain, Botlet, proto-Botlet, Agentlet, Capability, Trust Infrastructure, la distinción entre chatbot, agente y entia, la Faceta y las Atribuciones. Quien haya seguido los Capítulos 4 y 5 tiene en mano el vocabulario constructivo completo con el que la categoría agentiva puede ser razonada y construida — desde el espacio computacional que lo contiene todo hasta la escalera de tres peldaños por la que el trabajo encuentra su costo natural, y la cadena por la que la autoridad llega, delegada, a cada entia.

El Capítulo 6 desplaza la mirada del sistema individual al mercado. Permite a quien construye o invierte responder con disciplina la pregunta de dónde compite cada actor — propio o ajeno — y por qué un mismo eslabón de la cadena puede ser zona muy disputada o territorio aún abierto.

# 6. Las cinco capas de control

El sistema de la verdad responde la pregunta más grave del directorio, pero no la única. Cuando una organización pone agentes a operar sobre su negocio, quien tiene que confiar en ellos pregunta varias cosas, y cada pregunta pide su control. Las ordeno en cinco **capas de control**, siempre con ese adjetivo, para no confundirlas con las cuatro capas de la arquitectura que describe *AgencyDomains*: aquellas dicen cómo se arma un sistema; estas, qué necesita saber quien debe confiar en él. Son mi criterio, no un estándar de la industria. Se apoyan en los estándares que existen y en los controles que las industrias más exigentes ya piden antes de dejar actuar a la inteligencia artificial sin intervención humana.

## ¿Cuáles son?

**1 · La verdad.** *¿Los números y los registros son correctos?* Es el sistema de la verdad del capítulo 5, con su contrato y sus dos garantes, para los registros de los que la organización responde ante otros. Es la capa de control que no debería certificarse a sí misma.

**2 · La identidad y la autoridad.** *¿Quién actuó, en nombre de quién, y quién responde?* Esta capa pregunta quién recibió cada delegación. Puede ser una entia: tiene identidad propia y una historia que la distinguen de cualquier otra, actúa con permisos y atribuciones explícitos y en nombre de alguien, y responde ante quien le delegó por lo que recibió. O puede ser un agente suelto, o una pieza como un Botlet, sin identidad propia: actúa con la de la entia o la persona que lo usa, y por lo que hace responde ella. Ante terceros, cada acto tiene hoy una persona que responde por él, por sí misma o al frente de un área. Sin esta capa de control, la trazabilidad de la primera registra actos sin dueño.

**3 · El movimiento.** *¿Qué hacen los agentes, y hasta dónde deciden solos?* Los agentes y la plataforma en que corren: qué trabajo tiene delegado cada agente, con qué atribuciones escritas, bajo la supervisión de quién, y qué decide solo hoy. Hasta dónde puede llegar lo que deciden, y quién lo fija, lo respondo más abajo. Ojo con el nombre: esta capa de control no es la Capa 3 de la arquitectura de *AgencyDomains*, que es una capa del sistema; aquí la pregunta es la de quien observa lo que los agentes hacen.

**4 · La medición.** *¿Cómo sabemos que lo hacen bien, hoy y mañana?* Cada agente se prueba contra casos conocidos antes de operar, y se sigue midiendo mientras opera, con alarmas cuando su desempeño se degrada.

**5 · El criterio.** *¿Lo estamos construyendo bien, y podemos cambiar de rumbo?* Los estándares de la industria como punto de partida, y un equipo de arquitectura que decida qué debe existir y con qué estándares, y que pueda juzgar lo que el agente forma por su comportamiento, sus pruebas y su rastro, aunque no lea el código. Uso «criterio» en el sentido de juicio técnico de quien construye; no es el «criterio delegado» con que *La Organización en Tiempo Real* describe al agente.

Leídas juntas, se reparten los riesgos del capítulo 4. La quinta evita el callejón sin salida y acota el retraso. La primera y la cuarta responden por la calidad. La segunda y la tercera hacen gobernable la automatización.

## ¿Qué atraviesa las cinco?

Dos condiciones que cada capa de control tiene que cumplir.

**Las personas**: quién opera cada capa y gobierna su evolución, y con qué formación. Una construcción cuyo comportamiento no entiende nadie de la organización repite la dependencia que la organización quería dejar al dejar de comprar software.

**La reversa**: qué pasa cuando algo falla, y cómo se vuelve atrás sin detener el negocio. No tiene que ver con la reversibilidad personal del modo agentivo de *La Organización en Tiempo Real*, que es la de una persona que entra y sale del mundo agentivo con un gesto.

| Capa de control | Las personas | La reversa |
|---|---|---|
| 1 · La verdad | Los responsables de cada registro | Una corrección es un registro nuevo |
| 2 · La identidad y la autoridad | Quien concede y retira los permisos y las atribuciones | Un permiso o una atribución se retira en el acto, y lo hecho con ellos queda trazado |
| 3 · El movimiento | Los supervisores de cada proceso | Detener, pausar o revertir; seguir en modo manual |
| 4 · La medición | Quien define las pruebas y atiende las alarmas | El agente que se degrada pierde autonomía |
| 5 · El criterio | El equipo de arquitectura | Un componente puede reemplazarse sin rehacer el resto |

Cada celda es mi respuesta a una pregunta que una organización puede hacerse sobre su propio sistema o sobre cualquier oferta que reciba.

## ¿Hasta dónde puede decidir una entia?

La tercera capa de control pregunta hasta dónde deciden solos los agentes, y la respuesta no es técnica. Nada en la naturaleza de una entia le pone techo a lo que puede decidir u operar. Lo que fija ese techo es una regla que comparte toda la trilogía y que cabe en una línea: **la autoridad se delega, no se transfiere**. Quien delega conserva lo que delegó: puede revisarlo y puede retirarlo, y quien lo recibe responde ante él.[^montana]

De esa regla salen dos consecuencias. La primera es que, como la autoridad se delega, se puede delegar toda: lo rutinario, y también lo que es propio de un cargo, como asignar un presupuesto o atender a un cliente importante. La segunda es que, como no se transfiere, el techo lo fija quien la delegó. En una organización, eso es quien la gobierna: sus dueños y, por ellos, su directorio. El techo se fija por decisión, y puede fijarse alto desde el primer día. Lo que se abre con evidencia es cuánto decide hoy cada entia, siempre por debajo de ese techo, y se puede cerrar cuando se quiera. En el diseño que propone *La Organización en Tiempo Real*, la evidencia la junta y la presenta Recursos Cognitivos, el área que responde por las capacidades de personas y entias, y que no hace el trabajo que evalúa; abre quien tiene la autoridad que se delega, porque nadie delega lo que no es suyo. El techo lo fija quien gobierna, y el ritmo lo fija la evidencia, la que produce la cuarta capa de control: aun la organización que nace hoy con el techo más alto tarda en llegar a él lo que tarde la evidencia. Mi recomendación, que es método y no medida de la capa, y que *AURA* desarrolla: delegar el trabajo entero desde el primer día y pasar las decisiones una por una, con evidencia.

La herramienta con que se fija ese techo ya existe, y las organizaciones la usan con su gente: las **atribuciones**. Un cargo tiene atribuciones: qué puede decidir solo, hasta qué monto, en qué casos tiene que consultar y a quién. A una entia se le fijan de la misma manera, y las políticas de la organización rigen para ella como para cualquiera que trabaje en ella. No son lo mismo que los permisos de la segunda capa: los permisos dicen qué puede tocar; las atribuciones, qué puede decidir con lo que toca.[^atribuciones] Y no crecen al pasar de mano en mano. La entia de una persona, su **alero**, como lo llama *La Organización en Tiempo Real*, no tiene más permisos ni atribuciones que ella; y si una entia delega a su vez en otras, nadie delega más de lo que recibió.[^alero]

Delegar no descarga a quien delega: sigue **respondiendo** por lo que delegó. Quien recibe responde ante quien le delegó por lo que recibió, aunque reparta el trabajo entre otros agentes o lo resuelva con herramientas. Para eso hay que saber a quién se le delega. Un **agente suelto** es un agente sin identidad ni historia propias. Puede recordar y aprender, pero eso vive en su herramienta y en su modelo: si se cambian, es otro agente. Lo que hace no se le puede atribuir, y responde quien lo usa. Una **entidad de IA**, o **entia**, es un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. *La Organización en Tiempo Real* desarrolla la entia y su responsabilidad en su capítulo 9.[^entidad]

Ante la ley, ante los clientes y ante el regulador responde hoy la organización y, por ella, personas: las que la gobiernan o las que ellas nombran. Qué actos de una entia obligan a la organización frente a terceros lo fija cada país. Por eso la segunda capa de control pregunta en nombre de quién actuó un agente y quién responde por lo que hizo: cada eslabón responde ante el anterior, y hacia afuera la cadena termina hoy en personas.

En el extremo, una entia puede llevar la gerencia general de una organización, con una junta de personas que fija su mandato, le pide cuentas y puede cambiarle las atribuciones o removerla. *AURA* recorre ese caso. No todas las organizaciones van a querer llegar ahí, y este libro no lo exige ni lo descarta. Lo que sostiene es que las capas de control sirven a cualquier altura: la segunda deja escrita la cadena, la tercera guarda las atribuciones y abre con evidencia lo que cada agente decide, que es el ritmo y no el techo, la cuarta da la evidencia para ampliarlas, y la reversa permite retirarlas en el acto.

## ¿Cómo se corresponden con Trust Infrastructure?

*AgencyDomains* define Trust Infrastructure con cinco pilares: gobernanza, auditoría, validación, resiliencia y transparencia.[^pilares] Las capas de control miran el mismo terreno desde quien tiene que confiar, en vez de desde quien construye. Mi lectura de la correspondencia:

| Capa de control | Pilares de Trust Infrastructure que la sostienen |
|---|---|
| 1 · La verdad | Auditoría, más el contrato, el grado de verdad y el segundo garante |
| 2 · La identidad y la autoridad | Gobernanza |
| 3 · El movimiento | Gobernanza y resiliencia |
| 4 · La medición | Validación y transparencia |
| 5 · El criterio | Ninguno: es una condición de quien construye |

## ¿Vale también para lo que no se construye con agentes?

Sí, y por eso me parece un buen marco. Una suite licenciada y operada en casa cumple la primera capa de control con su propio núcleo de registros, y su proveedor responde por él. Cuando la misma suite agrega agentes, como están haciendo todos los proveedores, le aplican las otras cuatro igual que a una construcción propia. El marco le pide a cada forma de solución que responda las mismas preguntas. Si la suite es un servicio arrendado, quien opera ese núcleo es el proveedor, y entonces no es todavía un sistema de la verdad en el sentido del capítulo 5, que lo opera quien lo usa: el segundo garante hace más falta, no menos. El desarrollo a medida responde las cinco igual que cualquier otra forma, y suele fallar en la primera: quien lo hizo y quien lo audita son la misma organización.

Lo que cambia es cuál cuesta más. A quien arrienda, suele costarle la tercera capa de control, porque los agentes que el proveedor agrega corren en su nube y se gobiernan con sus reglas. Mi observación, sin medirla: a quien licencia y opera en casa le cuesta menos, porque ve dónde corren y qué hacen. A quien construye, la primera.

Un marco se prueba donde más cuesta cumplirlo. El capítulo siguiente lleva las cinco capas y las dos dimensiones a una industria que factura a millones de clientes, responde ante un regulador y cambia su catálogo más rápido de lo que ningún proyecto alcanza a seguir, y las contrasta con lo que esa industria ya publicó sobre sí misma.

[^pilares]: César Obach-Renner, *AgencyDomains: Arquitectura Agentiva*, capítulo 5, «Trust Infrastructure», «Los cinco pilares».
[^montana]: César Obach-Renner, *AURA: Camino Agentivo*, Parte IV, «La Montaña», sección «La regla y sus dos corolarios», y el caso de la junta y el gerente general en «Un caso para verlo entero».
[^atribuciones]: César Obach-Renner, *AgencyDomains: Arquitectura Agentiva*, capítulo 5, «Primitivas», sección «Atribuciones», donde la regla de que nadie delega más de lo que recibió vale para la cadena de delegación entre agentes.
[^alero]: César Obach-Renner, *La Organización en Tiempo Real*, capítulo 6, «La guardia».
[^entidad]: César Obach-Renner, *La Organización en Tiempo Real*, capítulo 9, «Recursos Cognitivos: la entia y su responsabilidad».

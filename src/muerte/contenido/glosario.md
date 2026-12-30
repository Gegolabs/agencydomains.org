# Glosario

::: glosario
Los términos de este libro, en una línea cada uno. El desarrollo de cada término vive en el capítulo indicado. Los términos que la trilogía ya definió, como la Línea Nadella o Trust Infrastructure, conservan su definición en el libro que los acuñó; aquí se repite, en una línea, la de los que este libro usa más.

**software como lo conocemos** — El negocio congelado en un software: descrito una vez, y cambiado solo cuando alguien abre un proyecto. Da lo mismo cómo se tenga: arrendado como servicio, licenciado y operado en la propia infraestructura o en la propia nube, o desarrollado a medida. Es lo que muere. Con el tiempo se reemplaza todo, aunque no todo a la vez. *(Capítulo 1.)*

**segunda fase** — El tramo del cruce en que, con la lógica del negocio ya en la capa de agentes, las organizaciones empiezan a reemplazar los propios sistemas de debajo. La primera fase colapsa la interfaz; la segunda, la forma de tener el software: el negocio descrito una vez y cambiado por proyecto. *(Capítulo 1; la primera fase, en AgencyDomains.)*

**lectura agéntica** — La forma de entender que un agente construye y cambia el sistema en que el agente es un programador más rápido: lo que sale de él es una aplicación que persiste y que alguien despliega y mantiene. Toma su nombre del mundo agéntico de *AgencyDomains*. *(Capítulos 3 y 7.)*

**lectura agentiva** — La forma de entender que un agente construye y cambia el sistema en que nadie lo programa de antemano: el agente atiende el trabajo y cristaliza lo que se repite en piezas propias, su memoria muscular. Es la de este libro. Toma su nombre del mundo agentivo de *AgencyDomains*. *(Capítulos 3 y 7.)*

**Botlet** — Una pieza que el agente ejecuta de memoria: código que resuelve siempre igual lo que se repite, sin consultar ningún modelo. Es la memoria muscular del agente y es suya: la forma, la mantiene y la sustituye él, aunque hoy el cuerpo de la pieza de partida, el proto-Botlet de *AgencyDomains*, lo escribe quien mantiene el catálogo: la Fábrica de la propia organización o un proveedor. El término es de *AgencyDomains*. *(Capítulo 3.)*

**Agentlet** — La pieza hermana del Botlet para lo que se repite en su forma pero pide juicio en cada caso: lleva un encargo declarado y un modelo dimensionado a la tarea, no el más grande, con presupuesto por ejecución, y escala cuando no está segura. También es del agente. El término es de *AgencyDomains*. *(Capítulo 3.)*

**Fábrica** — Los agentes de una organización forjando, sin personas en la línea, las piezas con que trabajan: cada uno las suyas, y algunos para el catálogo de todos. Vista desde la organización, es una fábrica de software propia. De ella salen piezas, no aplicaciones, y cada pieza pasa a ser del agente que la adopta; por eso no es la «fábrica digital» del capítulo 7, de la que salen aplicaciones. El término es de *AURA*. *(Capítulos 3 y 7.)*

**determinismo** — Con las mismas entradas y el mismo proceso, las mismas salidas. El software como lo conocemos lo tiene de nacimiento; el agente, no. Es el argumento más fuerte contra la tesis, y el libro lo concede en parte: en lo inmediato salva el núcleo que tasa y factura, no el negocio congelado a su alrededor, y el agente también lo produce, cuando convierte lo que se repite en Botlets. *(Capítulo 3.)*

**capa determinista** — Lo que hace siempre lo mismo con las mismas entradas: los Botlets, que el agente cristaliza cuando una tarea deja de necesitar juicio y que nadie escribe para él, y el núcleo de verdad, fuera de toda probabilidad, que opera la organización sobre una tecnología que permite auditarlo. *(Capítulos 3, 5 y 7.)*

**escalera de tres peldaños** — La forma de ordenar el trabajo del agente por lo que cuesta atenderlo: el Botlet (código, sin modelo), el Agentlet (un modelo dimensionado a la tarea, con presupuesto) y el razonamiento pleno (el modelo de frontera, reservado para lo nuevo). Ordena tres cosas: el costo, el tiempo de respuesta y la dependencia de proveedores ajenos. Dice dónde debería bajar el costo, no cuánto. *(Capítulo 3.)*

**Wingworking** — La práctica de trabajo entre una persona y una entia con que se escribió este libro: la persona fija el problema, decide y juzga; la entia propone, redacta y verifica, como el alero, el *wingman* que vuela junto al líder. *AURA* la describe como el paso de usar la inteligencia artificial como un chatbot a delegarle trabajo. *(Prefacio y colofón.)*

**alero (o alera)** — La entia de una persona: trabaja con ella y recibe lo que ella le delega, con permisos y atribuciones que nunca exceden los suyos. Es el *wingman* de Wingworking. El término es de *La Organización en Tiempo Real*. *(Capítulo 6; prefacio.)*

**wingcoding** — Wingworking aplicado a construir software: la persona especifica y decide como arquitecto, y la entia programa. Es de donde nació la práctica. *(Capítulo 1.)*

**arnés** — El entorno en que trabaja un agente: las herramientas, los permisos, la memoria y las reglas que lo rodean mientras atiende el trabajo. *(Capítulo 1.)*

**plantilla que cobra vida** — El punto de partida de un sistema propio: se instala completo y, desde el primer día, su dueño lo evoluciona con IA hasta que deja de ser la plantilla. *(Capítulo 3.)*

**trabajo que nunca se especificó** — El trabajo que ocurre alrededor de los sistemas y que hoy resuelven las personas a mano, porque el software solo automatiza lo que alguien especificó de antemano. *(Capítulos 1 y 3.)*

**tranquilidad comprada** — Lo que venía incluido al comprar software y nadie anotaba en el presupuesto: que muchos otros lo usaban, y que alguien respondía por él. Se nota recién cuando falta. *(Capítulo 4.)*

**sistema de registro** — El sistema que guarda la versión oficial de un dato. Su función sigue haciendo falta, la cumpla quien la cumpla, y el sistema de la verdad le agrega un contrato. *(Capítulos 4 y 5.)*

**sistema de la verdad** — Un sistema de registro que, además, garantiza que lo registrado es verdad, mediante un contrato con quienes lo usan y con dos garantes. Es siempre una pieza de tecnología, y la opera quien la usa. Es lo que vuelve adoptable a escala que el software sea el agente. *(Capítulo 5.)*

**dos garantes** — Lo que garantiza el contrato de un sistema de la verdad: la tecnología sobre la que corre, que cumple las seis propiedades y así permite auditar el registro, la haga quien la haga, y quien atestigua, un tercero independiente de quien registra, que provee el proceso de auditoría. Con solo el primero el registro se puede auditar, pero nadie lo audita; con solo el segundo se audita lo que pudo sobrescribirse. *(Capítulo 5.)*

**contrato de verdad** — La promesa escrita, verificable y respaldada de un sistema de la verdad, en el sentido técnico de acuerdo entre partes. Promete seis propiedades: no se borra, se corrige; el origen es trazable; es verificable por un tercero; es conciliable; habla un lenguaje común; y declara su grado de verdad. *(Capítulo 5.)*

**grado de verdad** — El estatus de cada asiento de un sistema de la verdad: declarado por alguien, verificado contra su fuente o inferido. No es un nivel de calidad: la calidad exigible es una sola. *(Capítulo 5.)*

**quien atestigua** — El segundo garante del contrato: verifica los registros de forma independiente de quien registra. Puede ser un auditor humano o un proceso automático; nunca la misma organización que registra. *(Capítulos 4 y 5.)*

**capas de control** — Las cinco capas que hacen confiable lo que se construye con agentes, cada una con la pregunta que responde: la verdad, la identidad y la autoridad, el movimiento, la medición y el criterio. No son las cuatro capas de la arquitectura de AgencyDomains. *(Capítulo 6.)*

**la verdad (capa)** — La primera capa de control: el sistema de la verdad, con sus dos garantes, para los registros de los que la organización responde ante otros. Responde si los números y los registros son correctos. *(Capítulo 6.)*

**la identidad y la autoridad (capa)** — La segunda capa de control: pregunta quién recibió cada delegación. Una entia tiene identidad propia y una historia que la distinguen, permisos y atribuciones explícitos y alguien que le delegó, ante quien responde por lo que recibió; un agente suelto o una pieza, sin identidad propia, actúa con la de quien lo usa, que es quien responde. Hoy, ante terceros, cada acto tiene una persona que responde por él. *(Capítulo 6.)*

**el movimiento (capa)** — La tercera capa de control: los agentes y la plataforma en que corren. Pregunta qué hacen y hasta dónde deciden solos: atribuciones escritas, supervisión de quien las delegó y el techo que fija quien gobierna la organización. *(Capítulo 6.)*

**atribuciones** — Lo que una entia puede decidir sola, hasta dónde y en qué casos debe elevar la decisión, fijado como las de un cargo. Con ellas quien gobierna la organización le pone techo a la autonomía de sus entias, y nadie delega más de lo que recibió. No son los permisos, que dicen qué puede tocar, ni las reglas del negocio, que hacen siempre lo mismo. El término es de *AgencyDomains*. *(Capítulo 6.)*

**entia** (f.; pl. *entias*) — Forma breve de *entidad de IA*; se pronuncia EN-tia y se escribe en minúscula. Un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. Su adjetivo es *éntico*. La palabra no afirma que piense, sienta ni sea persona. El término es de *La Organización en Tiempo Real*, que lo desarrolla en su capítulo 9. *(Capítulos 3 y 6.)*

**entidad de IA** — La forma completa de **entia**. *(Capítulo 6.)*

**agente suelto** — Un agente sin identidad ni historia propias. Puede recordar y aprender, pero eso vive en su herramienta y en su modelo: si se cambian, es otro agente. Lo que hace no se le puede atribuir, y responde quien lo usa. *(Capítulo 6.)*

**chatbot** — Un programa de IA que responde cuando le preguntan; si nadie le pregunta, no pasa nada. Un agente, además, actúa por su cuenta, recuerda y aprende. *(Entrada «Wingworking».)*

**Recursos Cognitivos** — El área que *La Organización en Tiempo Real* propone para responder por las capacidades de todos los que trabajan en la organización, personas y entias. En esa propuesta tiene dos lados, Recursos Humanos y Recursos Énticos; junta y presenta la evidencia con que las decisiones pasan a una entia, y no decide lo que es de otro; mientras el área no existe, evalúa Recursos Énticos. El término es de ese libro, que lo desarrolla en su capítulo 9. *(Capítulo 6.)*

**la medición (capa)** — La cuarta capa de control: cada agente se prueba contra casos conocidos antes de operar y se sigue midiendo mientras opera. La confianza en un agente no se declara: se mide. *(Capítulo 6.)*

**el criterio (capa)** — La quinta capa de control: los estándares de la industria como punto de partida y un equipo de arquitectura que decida qué debe existir y pueda juzgar lo que el agente forma, aunque no lea el código. Es la defensa contra el callejón sin salida. *(Capítulo 6.)*

**las personas (dimensión)** — La condición que atraviesa las cinco capas de control: quién opera cada capa y gobierna su evolución, y con qué formación. *(Capítulo 6.)*

**la reversa (dimensión)** — La condición que atraviesa las cinco capas de control: qué pasa cuando algo falla y cómo se vuelve atrás sin detener el negocio. No es la reversibilidad personal del modo agentivo. *(Capítulo 6.)*
:::

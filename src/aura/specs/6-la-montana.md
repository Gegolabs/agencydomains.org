# La Montaña

*Cinco refugios, cinco senderos y una cumbre: en qué orden se recorre el camino*

<!-- libro
Casos de Uso acaba de elegir el primer paso; falta el orden de todos los demás. Este capítulo lo dibuja como un ascenso hacia la organización en tiempo real, y con él el libro responde su cuarta pregunta: por dónde se sube.
/libro -->

---

## Introducción · La Tesis

En muchas salas donde se presenta un diagnóstico se repite un mismo momento. La organización ya sabe en qué etapa de IRIS está y en qué nivel de MOTOR. Tiene el terreno levantado y un portafolio de casos priorizado, con los casos DUAL al frente. La presentación termina, alguien agradece, y entonces quien dirige hace la pregunta que ninguna de las láminas contestó: *entendido — ¿y por dónde empiezo?*

No pregunta por el primer caso de uso; ese ya lo eligió. Pregunta por el orden de todo lo demás. Si hay que ordenar primero los datos o poner primero agentes a trabajar junto a la gente. Si la estructura se toca al principio o al final. Si los sistemas viejos se reemplazan antes o después. Pregunta, en una palabra, por el itinerario.

Una respuesta habitual es una sola secuencia: primero los datos, después la analítica, después la automatización, y al final — algún día — los agentes. No es una mala ruta; este capítulo la incluye, y la llama la prudente. Como respuesta única, en cambio, tiene dos límites. El primero es que deja años de inversión antes del primer resultado que alguien fuera del área de tecnología pueda ver. El segundo es más grave: supone que todas las organizaciones llegan con el mismo problema. No es así. Una llega ahogada en trabajo manual. Otra, cansada de que cada área tenga su propia cifra. Otra, con sistemas que ya no dan más. A cada una el orden único le resuelve, con suerte, el dolor de otra.

Este capítulo sostiene una respuesta distinta:

**Lo que hay que construir es lo mismo para todas las organizaciones. Lo que cambia es el orden, y el orden lo decide el dolor.**

El capítulo la recorre de abajo hacia arriba: la figura, los cinco refugios y el equipo, los cinco senderos, el método con que se sube y el tramo final, que todos comparten. Termina con lo que este itinerario no afirma, que en un terreno tan nuevo importa tanto como lo demás.

<!-- standalone -->
### La Montaña en AURA

La Montaña es la sexta especificación de **AURA** (Arquitectura Unificada de Referencia Agentiva), y la última del camino. Las cinco anteriores responden tres preguntas: **IRIS** y **MOTOR**, dos modelos de capacidad, dicen dónde está una organización en el eje del SABER y en el del HACER; **Data Canon** y **Wingmap** levantan el terreno — el dato gobernado y los procesos reales —; **Casos de Uso** elige el primer paso. La Montaña responde la cuarta: por dónde se sube. Se lee sola, pero da por conocidos los nombres de esas cinco piezas.
<!-- /standalone -->

---

## ¿Por qué una montaña?

![La Montaña — cinco refugios, cinco senderos y una cumbre: el camino agentivo a la organización en tiempo real](figuras/a06-montana.png)

Los planes de transformación suelen dibujarse como una flecha: fase uno, fase dos, fase tres, de izquierda a derecha. La flecha tiene una virtud — se entiende de un vistazo — y esconde tres cosas que quien va a recorrer el camino necesita saber.

<!-- standalone -->
Esconde que **hay un destino, y que es uno solo**. Una flecha puede prolongarse para siempre; una montaña tiene cumbre. La de esta figura es la **organización en tiempo real**, la que da título a *La Organización en Tiempo Real*, segundo libro de esta serie, y que AURA nombra como el lugar al que se va. La organización en línea accede a su información y espera a que una persona la mire, la interprete y decida. La que opera en tiempo real detecta, interpreta, decide y actúa de forma continua, con sistemas que las personas diseñan y gobiernan. IRIS la ve empezar en su etapa 5 y la da por plena en la 10; la cumbre es la plena. En ella la inteligencia artificial decide y opera, hasta donde se lo fijan las personas que la gobiernan. Los dos términos de la figura trabajan juntos y no son lo mismo: la organización en tiempo real es el destino, se llegue como se llegue; el camino agentivo es la manera de subir que propone esta serie.
<!-- /standalone -->
<!-- libro
Esconde que **hay un destino, y que es uno solo**. Una flecha puede prolongarse para siempre; una montaña tiene cumbre. La de esta figura es la **organización en tiempo real**, la que da título al libro anterior de esta serie y que este libro nombra desde su prefacio como el lugar al que se va. La organización en línea accede a su información y espera a que una persona la mire, la interprete y decida. La que opera en tiempo real detecta, interpreta, decide y actúa de forma continua, con sistemas que las personas diseñan y gobiernan. IRIS la ve empezar en su etapa 5 y la da por plena en la 10; la cumbre es la plena. En ella la inteligencia artificial decide y opera, hasta donde se lo fijan las personas que la gobiernan. Los dos términos de la figura trabajan juntos y no son lo mismo: la organización en tiempo real es el destino, se llegue como se llegue; el camino agentivo es la manera de subir que propone esta serie.
/libro -->

Esconde también que **no todos parten del mismo lugar**. En el montañismo nadie pregunta cuál es *el* camino a una cumbre: pregunta por cuál cara se sube. La misma montaña tiene una ruta larga y segura, una corta y expuesta, una que casi nadie intenta. Ninguna es la correcta en abstracto; cada una lo es para una cordada, con su experiencia, su equipo y su apuro. En la figura, al pie de la montaña hay una ciudad, y en ella cinco **campamentos base**. Cada uno lleva el nombre de un dolor, dicho en la voz de la organización que lo sufre.

Y esconde, sobre todo, que **subir cuesta, y que cuesta distinto según por dónde**. La flecha no tiene pendiente. La montaña sí: cada sendero tiene sus tramos difíciles, marcados en la figura con un triángulo, y tiene sus **refugios**, los lugares donde algo queda construido y desde donde se sigue. Los refugios son los mismos cinco para todos. Un sendero se distingue de otro por el refugio por el que entra y por el orden en que recorre los demás.

Y la flecha esconde algo más: que **el final es común**. Todos los senderos se juntan en el campamento alto, y desde ahí queda un solo tramo, el más largo de la subida.

---

## Los Cinco Refugios

Toda organización se sostiene sobre lo mismo. La tradición lo resume en tres palabras — gente, procesos y tecnología —, y este itinerario necesita dos precisiones para que la lista le sirva. La tecnología tiene dos mitades que se construyen por separado y casi nunca al mismo tiempo: los **datos**, que son lo que la organización sabe, y los **sistemas**, que son aquello con que opera. Y hay algo que la tríada da por supuesto y que los agentes obligan a escribir: el **gobierno**, es decir, quién decide qué. Quedan cinco pilares: **personas, sistemas, datos, gobierno y procesos**.

<!-- standalone -->
En cada pilar hay algo que construir, y eso es un refugio: una capacidad que queda en pie y que el resto de la subida usa. No es una fase que se cierra ni un nivel que se alcanza; la organización la tiene desde ese momento. Los nombres de los cinco dicen lo que se obtiene en cada uno, y ninguno es nuevo para el lector de esta serie: cada refugio se apoya en una pieza que AURA u otro libro de la serie ya definieron. El itinerario los pone en la misma ladera.
<!-- /standalone -->
<!-- libro
En cada pilar hay algo que construir, y eso es un refugio: una capacidad que queda en pie y que el resto de la subida usa. No es una fase que se cierra ni un nivel que se alcanza; la organización la tiene desde ese momento. Los nombres de los cinco dicen lo que se obtiene en cada uno, y ninguno es nuevo para el lector de esta serie: cada refugio se apoya en una pieza que este libro u otro ya definieron. El itinerario los pone en la misma ladera.
/libro -->

### Delegación · el refugio de las personas

En el refugio Delegación, cada persona tiene una entidad de IA — una **entia** — que hace su trabajo con ella. *La Organización en Tiempo Real* la llama su **alero**, o su alera: el compañero de ala — el *wingman* de la aviación — que vuela junto a quien lidera la formación y cubre lo que ese piloto no alcanza a ver. No se queda en ayudar dentro de una tarea; se le encarga la tarea completa: la persona dice qué quiere, corrige lo que no sale bien y autoriza el resultado.

<!-- standalone -->
AURA ya le dio nombre: **Wingworking**, la transición del nivel 2 al 3 de MOTOR, de la asistencia a la delegación. Con él empieza también la historia que *La Organización en Tiempo Real* cuenta en su cuarta cara: el alero que madura de asistente a mediador, y de mediador a representante. Aquel libro deja una advertencia que vale entera para este refugio: la representación no se compra, se cultiva. Cada mes de trabajo compartido es el material del que sale la confianza del mes siguiente, y ese tiempo no se puede saltar. Por eso se delega desde el primer día, y no cuando ya se confía. Lo que se delega el primer día es el trabajo, entero; no las decisiones ni la palabra: hablar por la persona ante terceros llega después.
<!-- /standalone -->
<!-- libro
Este libro ya le dio nombre: **Wingworking**, la transición del nivel 2 al 3 de MOTOR, de la asistencia a la delegación. Con él empieza también la historia que *La Organización en Tiempo Real* cuenta en su cuarta cara: el alero que madura de asistente a mediador, y de mediador a representante. Aquel libro deja una advertencia que vale entera para este refugio: la representación no se compra, se cultiva. Cada mes de trabajo compartido es el material del que sale la confianza del mes siguiente, y ese tiempo no se puede saltar. Por eso se delega desde el primer día, y no cuando ya se confía. Lo que se delega el primer día es el trabajo, entero; no las decisiones ni la palabra: hablar por la persona ante terceros llega después.
/libro -->

Hay una razón más por la que este refugio es distinto de los otros cuatro. Los demás se construyen *para* la gente. Este lo construye la gente, una persona a la vez, cambiando un hábito. Por eso se levanta como *La Organización en Tiempo Real* pide que se despliegue todo lo que toca al trabajo de cada uno: por modo y no por mandato.

### Fábrica · el refugio de los sistemas

En el refugio Fábrica, los agentes de la organización forjan las piezas con que trabajan, sin personas en la línea de producción. Cada agente forja las suyas, y algunos forjan para el catálogo de todos. Lo que sale se juzga contra pruebas; lo que hay en medio corre solo.

La imagen viene de la manufactura, que tiene un nombre para la planta que trabaja sin nadie adentro: *dark factory*, la fábrica que funciona a oscuras porque no queda quien necesite la luz. Llevada al software — una *Software Dark Factory* — es lo que permite lo que *La muerte del software como lo conocemos* llama **cada cual su sistema**: la organización deja de tener su negocio congelado en un software que solo cambia cuando alguien abre un proyecto, y pasa a tener un sistema propio que evoluciona con ella.

De esa fábrica salen piezas, no aplicaciones. *AgencyDomains* las llama **proto-Botlets**: capacidad operativa pre-forjada que queda en un catálogo. El agente que atiende un trabajo toma una pieza del catálogo, la configura para su caso y la hace suya; desde ese momento es su Botlet, tan suyo como un gesto aprendido. Cuando ninguna pieza le sirve, forja la que falta. Un agente forjador no le construye el Botlet a nadie: alimenta el catálogo del que los demás parten. *AgencyDomains* describe hacia dónde madura esa práctica: primero los agentes configuran piezas hechas, después participan en escribirlas, y en el límite las generan ellos mismos, y el que más sabe generar es el que más deja en el catálogo.

> **Dos maneras de mirar la Fábrica**
>
> Mirada desde los agentes, la Fábrica no es un lugar: son los agentes de la organización forjando las piezas con que trabajan, cada uno las suyas y algunos para el catálogo de todos.
>
> Mirada desde la organización, es una fábrica de software como las que ya conoce: recibe especificaciones, produce piezas probadas y se mide por su capacidad y su calidad. Cambian dos cosas. Es propia, y en la línea no hay personas.
>
> Las dos vistas son ciertas. La primera sirve para diseñarla; la segunda, para gobernarla. Quien viene de dirigir una fábrica de software puede usar casi todo lo que sabe, salvo una idea: esta no entrega aplicaciones terminadas. Entrega piezas, y cada pieza pasa a ser de quien la adopta.

En este refugio la organización crea la capacidad con que logra el resto del camino: cada uno de los otros cuatro refugios se levanta con piezas, y las piezas salen de una fábrica, al principio la del taller y después la propia. No todo sale de aquí a la vez. El núcleo del que la organización responde ante terceros — lo que *La muerte del software como lo conocemos* llama el **sistema de la verdad** — lo opera la propia organización, sobre tecnología que hoy se compra; también ese núcleo se reemplaza, y se reemplaza en sombra: lo nuevo corre junto a lo viejo, sin efecto, hasta que un tercero comprueba que hace lo mismo. A lo que haga ese trabajo, hoy o mañana, se le exige lo mismo: un contrato de verdad.

### Conocimiento · el refugio de los datos

<!-- standalone -->
En el refugio Conocimiento, la organización pregunta y un agente responde, sobre datos reunidos, gobernados y en un mismo idioma. El nombre viene de la Pirámide del Valor con que abre AURA — datos, información, conocimiento, acción —: el refugio no se da por levantado cuando los datos están ordenados, sino cuando alguien que dirige puede usarlos sin intermediarios. La especificación con que se construye es **Data Canon**: un canon central con la semántica adoptada de los estándares del sector, una política de calidad de la que responde el directorio, y agentes que lo operan.
<!-- /standalone -->
<!-- libro
En el refugio Conocimiento, la organización pregunta y un agente responde, sobre datos reunidos, gobernados y en un mismo idioma. El nombre viene de la Pirámide del Valor con que abre este libro — datos, información, conocimiento, acción —: el refugio no se da por levantado cuando los datos están ordenados, sino cuando alguien que dirige puede usarlos sin intermediarios. La especificación con que se construye es **Data Canon**: un canon central con la semántica adoptada de los estándares del sector, una política de calidad de la que responde el directorio, y agentes que lo operan.
/libro -->

<!-- standalone -->
Lo que este refugio compra tiene nombre en AURA: el **Salto Cuántico**, el paso de la etapa 4 a la 5 de IRIS. Antes de él, una pregunta de negocio que nadie previó cuesta semanas, y por eso las organizaciones racionan sus preguntas. Después, cuesta segundos, y se hacen las que nunca se hacían. Quien llega a este refugio no tiene todavía una organización que actúe sola; tiene una que por fin se ve.
<!-- /standalone -->
<!-- libro
Lo que este refugio compra tiene nombre en este libro: el **Salto Cuántico**, el paso de la etapa 4 a la 5 de IRIS. Antes de él, una pregunta de negocio que nadie previó cuesta semanas, y por eso las organizaciones racionan sus preguntas. Después, cuesta segundos, y se hacen las que nunca se hacían. Quien llega a este refugio no tiene todavía una organización que actúe sola; tiene una que por fin se ve.
/libro -->

### Coordinación · el refugio del gobierno

En el refugio Coordinación queda escrito quién decide qué, y los compromisos entre áreas — quién le debe qué a quién, y para cuándo — los lleva un registro que los agentes mantienen.

*La Organización en Tiempo Real* lo llamó el **Estado Mayor** y le dio tres mecanismos: la decisión que se prepara consultando a cada uno por separado en vez de reunirlos a todos, la memoria colectiva que recuerda lo que se decidió y por qué, y el ciclo que no deja compromiso sin revisar. Conserva aquí su frontera: prepara la decisión y no la toma; recuerda los compromisos y no los contrae; persigue el cierre y no firma.

<!-- standalone -->
Este refugio es también donde se vuelve concreto el tercero de los ejes de cambio profundo con que abre AURA. Mientras los agentes solo consultan, la pregunta de gobierno es quién puede ver qué. Cuando empiezan a actuar, pasa a ser qué puede hacer cada agente, bajo qué condiciones y con qué rastro. Esa pregunta no admite respuesta improvisada, y aquí se responde por escrito.
<!-- /standalone -->
<!-- libro
Este refugio es también donde se vuelve concreto el tercero de los ejes de cambio profundo con que abre este libro. Mientras los agentes solo consultan, la pregunta de gobierno es quién puede ver qué. Cuando empiezan a actuar, pasa a ser qué puede hacer cada agente, bajo qué condiciones y con qué rastro. Esa pregunta no admite respuesta improvisada, y aquí se responde por escrito.
/libro -->

Lo que se escribe en este refugio es condición del último tramo. No se puede delegar una decisión en una entia si antes no está escrito quién la tomaba, con qué margen y ante quién respondía.

### Mirador · el refugio de los procesos

En el refugio Mirador, la organización ve cómo se hace de verdad su trabajo. No cómo dicen los manuales que se hace, ni cómo lo recuerda quien lo diseñó hace años: cómo se hace hoy, con sus atajos, sus planillas paralelas y sus excepciones.

<!-- standalone -->
Lo levanta **Wingmap** en su modo pasivo: agentes con permiso de lectura sobre los canales de la organización reconstruyen, sin entrevistas ni talleres, dos mapas vivos y conectados: el del proceso y el del recorrido de la información. La especificación Wingmap explica por qué no se puede obtener lo mismo preguntando — quien ejecuta un proceso no puede describir en abstracto lo que hace en concreto —, y también dónde la técnica no llega: lo que ocurre fuera del rastro digital no se ve, y observar a las personas exige su consentimiento antes, no después.
<!-- /standalone -->
<!-- libro
Lo levanta **Wingmap** en su modo pasivo: agentes con permiso de lectura sobre los canales de la organización reconstruyen, sin entrevistas ni talleres, dos mapas vivos y conectados: el del proceso y el del recorrido de la información. El capítulo de Wingmap explica por qué no se puede obtener lo mismo preguntando — quien ejecuta un proceso no puede describir en abstracto lo que hace en concreto —, y también dónde la técnica no llega: lo que ocurre fuera del rastro digital no se ve, y observar a las personas exige su consentimiento antes, no después.
/libro -->

Mirador y Conocimiento son refugios vecinos, y es fácil confundirlos. Desde el Mirador se ve cómo se trabaja. En Conocimiento se sabe qué pasa en el negocio. Una organización puede tener cifras impecables de un proceso que nadie entiende, y también lo contrario.

### Dos reglas para los cinco

La primera: **en cada refugio se queda lo que se necesite, y en el primero, a fondo.** El primer refugio de cada sendero es el que responde a su dolor; ahí no se pasa de largo. En los demás se construye lo que la subida pide, que puede ser poco: quien entra por Delegación necesita de la Fábrica, al principio, apenas las piezas que usan sus aleros.

La segunda: **un refugio no es un nivel de capacidad.** IRIS y MOTOR miden a la organización; el refugio se levanta para el proceso que se está subiendo, a la altura que el diagnóstico permita ese día, y se vuelve a visitar con el proceso siguiente. Los modelos dicen hasta dónde se puede llegar hoy. El itinerario dice en qué orden ir.

---

## El Itinerario y el Diagnóstico

IRIS y MOTOR dicen dónde está la organización; Data Canon y Wingmap, sobre qué terreno pisa; el portafolio, qué caso atacar primero. El itinerario no repite ese trabajo.

Los ordena. Las especificaciones del terreno resultan ser las herramientas de dos de los refugios. Los modelos de capacidad fijan hasta qué altura se puede levantar hoy cada uno, y sus reglas siguen valiendo adentro: en MOTOR cada nivel incluye los cimientos de los anteriores, y poner agentes autónomos sobre una organización sin la gobernanza de los niveles bajos genera riesgo y no valor. Este itinerario lee esa regla así: lo que MOTOR pide es la gobernanza de cada nivel, no una temporada en él; por eso su método recomienda delegar desde el primer día, con el taller en pie. El portafolio dice cuál es la primera rebanada. Y el itinerario contesta la pregunta de la sala: por dónde se empieza, y por dónde se sigue.

El itinerario ordena, y recomienda un método para subir. No recomienda productos, inversiones ni plazos: dice qué consecuencias tiene cada orden. Elegir el sendero es, como elegir la estrategia del portafolio, una decisión explícita de quien dirige, y revisable. MOTOR deja a la consultoría el orden de lo que se implementa; el itinerario ordena otra cosa, las capacidades que una organización necesita tener en pie, y deja a la consultoría qué se implementa en cada una.

<!-- standalone -->
AURA responde cuatro preguntas: **¿dónde estoy?**, **¿sobre qué terreno?**, **¿qué hago primero?** y **¿por dónde subo?** La última es la de este capítulo.
<!-- /standalone -->
<!-- libro
Este libro responde cuatro preguntas: **¿dónde estoy?**, **¿sobre qué terreno?**, **¿qué hago primero?** y **¿por dónde subo?** La última es la de este capítulo.
/libro -->

---

## El Equipo

Nadie sube sin equipo, y el equipo es el mismo en los cinco senderos. Se llama **el taller**.

El taller es una fábrica básica con las luces encendidas. Los agentes ya construyen lo que cada refugio necesita — las cargas de datos, las piezas de un proceso, las primeras piezas del catálogo del que cada alero arma sus herramientas —, pero hay personas en la línea: alguien revisa lo que el agente hizo, alguien lo integra con lo demás, alguien lo pone en marcha. Con eso suele alcanzar para levantar el primer refugio de cualquier sendero, y también el segundo.

El taller trae además, desde el primer día, la *Trust Infrastructure* que MOTOR pide en su nivel 2 — protección de los datos sensibles y rastro de todo lo que un agente hace —, y con ella lo que *La muerte del software como lo conocemos* exige de cualquier agente que actúa: identidad propia, permisos explícitos y alguien que responde por cada acto. Ningún sendero sale sin ella, porque sin ella el primer refugio se levanta sobre arena. Con la identidad propia empieza la historia del agente, y las dos hacen de él una **entidad de IA**, una **entia**: su identidad y su historia no dependen de la herramienta ni del modelo sobre los que corre, y lo que hace se le puede atribuir y tiene consecuencia para ella. Por eso se le puede asignar una responsabilidad, y por eso la identidad se exige desde el taller. De ahí sale también la segunda regla del método: nadie hace sin estar habilitado. Antes de que una entia haga su trabajo se le abre, además, una entrada propia a cada sistema que ese trabajo usa.

A ese equipo la organización le suma, desde el primer proyecto, una función que antes no tenía: **Recursos Énticos**. Responde por las capacidades de las entias de la organización, como Recursos Humanos responde por las de las personas: qué entia va a qué cargo, si puede ejercerlo, cómo se evalúa y cuándo se la cambia o se la da de baja. Es además quien evalúa en la *sombra*, que explica la sección del método: junta la evidencia y la presenta a quien decide. Informática asegura que la entia corra, como el servicio médico asegura que una persona esté sana; ninguno de los dos dice si sabe hacer su trabajo. El gerente sigue respondiendo por el resultado de su área.

Recursos Énticos nace como un rol del primer proyecto, de dos o tres personas a tiempo parcial, y con el tiempo se vuelve permanente. Trabaja en paralelo con Recursos Humanos, que no cambia de nombre ni pierde nada de lo suyo: el sueldo, la salud, el descanso, la ley laboral y la vida fuera del trabajo son solo de las personas. Cuando la organización lo decide, los dos se reúnen en **Recursos Cognitivos**, el área que responde por las capacidades de todos los que trabajan en ella, personas y entias. La desarrolla el capítulo 9 de *La Organización en Tiempo Real*. Los sherpas pueden ayudar a armarla, y la función es de la organización.

Al taller y a la Fábrica los separa la evidencia, no las herramientas. Apagar las luces quiere decir que la línea corre sola: que lo que un agente produce lo prueba, lo mide y lo juzga algo distinto de ese agente, que hay vuelta atrás cuando falla, y que las personas se ocupan solo de pedir y de evaluar. Eso se consigue acumulando pruebas de que la línea no necesita que la miren, y por eso la Fábrica es un refugio por derecho propio y no parte del equipo. Toda organización sube con un taller; la fábrica propia, en cambio, hay que levantarla.

El equipo lo puede cargar la propia organización, o lo pueden llevar **sherpas**: gente que ya conoce la montaña y sube con uno. Es una conveniencia que cada organización decide, como la decide cada expedición. No cambia la ruta, ni la cumbre, ni de quién es lo que queda construido.

---

## Los Cinco Senderos

Los refugios forman un ciclo: Coordinación, Mirador, Delegación, Fábrica, Conocimiento, y de vuelta a Coordinación. Cada sendero entra al ciclo por el refugio de un pilar — el que responde a su dolor — y lo recorre desde ahí; por eso cada uno lleva el nombre de su pilar. Lo que sigue los describe uno por uno: quién sale de ese campamento, qué obtiene primero y dónde se le pone difícil la subida.

Los triángulos de la figura marcan los escollos propios de cada sendero, y son de dos clases. Los que están antes del primer refugio son lo que cuesta ese refugio cuando se lo levanta primero, sin ninguno de los otros en pie. Los que están entre dos refugios son el precio del orden que ese sendero eligió. Quien llega más tarde a un refugio paga también su costo, casi siempre más liviano, y la figura no lo vuelve a dibujar: el consentimiento para observar lo necesitan los cinco senderos, y solo el de procesos lo paga al salir. Los escollos no pesan todos lo mismo, así que contarlos no alcanza para comparar dos senderos.

### «Todo se hace a mano» · personas primero

De este campamento sale la organización a la que el trabajo le creció más rápido que el equipo. Cada pedido, cada alta, cada conciliación pasa por personas que copian datos de una pantalla a otra. Se contrató gente, y la gente nueva también se llenó.

Su primer refugio es **Delegación**, y su primer resultado son horas: las que cada persona recupera. La persona que quiere un alero lo recibe, y entra entera, con todo su trabajo: el alero trabaja en los sistemas que ya existen, con una identidad propia y permisos que nunca exceden los de su persona. No hace falta cambiar ningún sistema ni ordenar ningún dato para empezar: el alero hace por la persona lo que ella hacía y donde lo hacía, y ella decide. Por eso a esta ruta se la llama **la rápida**, y es la que sirve cuando hace falta mostrar algo pronto y con poca inversión. Lo que sí hace falta es habilitar: abrirle al alero una entrada propia a cada sistema que ese puesto usa, y es lo que más pesa de este sendero.

Tiene cuatro escollos. Los dos primeros son de entrada. *Delegar desde el primer día* exige que la gente cambie un hábito antes de ver el beneficio. Los *permisos de cada alero* obligan a decidir, temprano, qué puede ver y hacer cada alero y quién responde por él: la persona responde por lo que le encarga, y Recursos Énticos, de que sea capaz de hacerlo. Los otros dos son de su orden. El *miedo al reemplazo* es el de quien entrena a su alero y se pregunta qué pasa después con su puesto: si nadie se lo dice, enseña mal o enseña lento. Y los *datos sucios* son la sorpresa de este sendero: el alero trabaja sobre lo que hay, y un error que una persona cometía diez veces al día, él lo comete mil.

Este sendero es para la organización a la que le duele la cantidad: el trabajo no cabe en las manos que hay. Si lo que duele es la dispersión — que nadie sepa cuál es la manera buena de hacer algo —, su campamento es otro, y se sale mirando.

Delegar primero tiene un precio. Cada alero aprende la manera de su persona, tal como es, y ordenar esas maneras queda para el Mirador, que en este sendero es el último refugio. Tiene también dos condiciones. La primera es la que Wingmap pone a su modo activo: se entra por voluntad, empezando por quien lo quiere. La segunda es que la persona que entra, entra completa: si al alero le falta la entrada a un solo sistema, ella vuelve a la pantalla por eso, y termina volviendo por todo.

El Mirador se posterga, y no se salta. Del trabajo delegado queda registro, y ese registro muestra lo que hace cada alero, pero no cómo viaja la información entre un puesto y otro. Quien sube por aquí levanta el Mirador antes de subir al campamento alto. Sin el mapa de cómo fluye el trabajo no hay gemelo digital de la operación, y sin él no hay último tramo.

### «Nuestros sistemas se quedaron atrás» · sistemas primero

De este campamento sale la organización a la que le pesan sus sistemas centrales. Son caros de cambiar y ajenos a todo lo que la inteligencia artificial permite. Cada mejora es un proyecto, y el negocio va más rápido que el software que lo sostiene.

Su primer refugio es la **Fábrica**, y su primer resultado no es un sistema nuevo sino la capacidad de tener uno propio, que cambia cuando el negocio cambia. Es el sendero de un equipo de tecnología con mandato para transformar su propio oficio antes de transformar el de los demás.

Tiene cuatro escollos. *Decidir qué se sigue comprando* es el primero, porque no todo se construye a la vez, y evita el error más caro: intentar construirlo todo de una vez. *Especificar en vez de programar* le cambia el oficio al equipo: deja de escribir el sistema y pasa a fijar qué piezas hacen falta, con qué estándares y contra qué pruebas se juzga lo que los agentes forjan. *Confiar en lo que nadie leyó* es el más profundo: la fábrica produce software que ninguna persona revisó línea por línea, y la confianza tiene que salir de otra parte — de pruebas, de mediciones, de que juzgue alguien distinto del autor —. El cuarto aparece después del refugio: *convivir con el sistema viejo*: lo nuevo corre junto a él, en sombra, hasta que un tercero comprueba que hace lo mismo, y solo entonces se lo retira.

Es **la ambiciosa**: la más larga hasta el campamento alto, porque empieza por construir la capacidad de construir. Deja a la organización dueña de su sistema. Del sistema de la verdad compra hoy la tecnología, y lo opera ella; cuándo la reemplaza lo dice la sombra de cada caso.

### «Decidimos a ciegas» · datos primero

De este campamento sale la organización que tiene la información y no la puede usar. Está repartida en sistemas que no se hablan. Finanzas da una cifra y Operaciones otra. Una pregunta nueva es un proyecto, y por eso casi nadie hace preguntas nuevas.

Su primer refugio es **Conocimiento**, y su primer resultado son respuestas: una pregunta de negocio hecha a un agente y contestada en segundos, con datos que se pueden comprobar. Es el Salto Cuántico, vivido por quien dirige.

Sus tres escollos están todos antes del refugio. La *inversión antes del primer valor*: hay que reunir y ordenar antes de poder preguntar. Las *fuentes dispersas*: cada sistema guarda lo suyo a su manera. Y *un modelo común de datos*: acordar, una vez y para toda la organización, qué significa cada cosa.

Es **la prudente**. No toca la forma de trabajar de nadie hasta muy arriba, y lo que construye no se pierde aunque todo lo demás se demore. Es también la que más tarda en mostrar un resultado, y quien la elige tiene que poder esperar.

### «Nos pesa la burocracia» · gobierno primero

De este campamento sale la organización con demasiados pasos entre quien sabe y quien decide. La información sube y baja por capas que la retrasan, la resumen y a veces la cambian. Puede que la organización funcione bien; sostener ese transporte cuesta igual.

Su primer refugio es **Coordinación**, y su primer resultado es que la información deja de viajar por personas: quien decide tiene delante lo que necesita, sin esperar a que alguien se lo resuma. Este sendero se malentiende con facilidad, así que conviene decirlo de entrada: no se quitan jefes. El trabajo de quien coordina tiene tres partes: llevar la información de un lado a otro, responder por un resultado y formar a las personas a su cargo. Al salir, solo la primera pasa a las entias, y pasa por la sombra. Las otras dos siguen en personas: alguien con nombre responde por el resultado, y alguien enseña. Así se aplica a la estructura la primera ley de *La Organización en Tiempo Real*, que no se vende quitando: se vuelve innecesaria la intermediación. Cuánto más se delegue después es asunto del último tramo.

Sus cuatro escollos son los más duros de la montaña. El *mandato del dueño*: sin él no empieza, y un gerente no puede dárselo a sí mismo. El *destino de cada gerente*: se declara el primer día, para todos a la vez, qué va a pasar con cada uno, porque quien no sabe su destino defiende su puesto. El *registro de compromisos*: lo que el gerente llevaba de memoria tiene que existir por escrito antes de que deje de llevarlo. Y la *sombra*, que es la compuerta: los gerentes siguen coordinando como siempre, y las entias coordinan en paralelo y sin efecto: lo que preparan no se usa. Recursos Énticos compara lo uno con lo otro y presenta la evidencia. Cuándo pasa la coordinación a las entias no lo deciden los gerentes: decide quien dio el mandato. Ese día el transporte pasa entero; sin esa prueba no se retira nada.

Solo este sendero empieza por mandato, porque el Estado Mayor es la única cara de *La Organización en Tiempo Real* que vive la organización y no cada persona: nadie puede activar para sí solo una manera de coordinar a todos. Lo que toca el trabajo de cada uno se despliega también aquí por modo.

Es **la radical**, y lo es solo para quienes coordinan: para quienes ejecutan, el cambio es el de cualquier otro sendero, y les llega cuando su proceso sube a Delegación. Se recorre por partes, empezando de preferencia por un área que está naciendo, donde nadie tiene todavía el papel de transporte. Paga al principio lo que los demás senderos pagan arriba, en el segundo hito del último tramo, y su final es más corto.

### «Cada quien a su manera» · procesos primero

De este campamento sale la organización donde el mismo trabajo se hace de formas distintas según quién lo haga. Dos personas del mismo equipo activan el mismo servicio con pasos diferentes. Nadie está haciendo nada mal; simplemente nadie sabe cuál de las maneras es la buena, ni cuántas hay.

Su primer refugio es el **Mirador**, y su primer resultado es un mapa: el del trabajo real, reconstruido en semanas, o en pocos meses si el proceso es lento, sin entrevistas ni talleres, y confirmado después en unas pocas sesiones con quienes hacen el trabajo. Con el mapa en la mano, la organización ve cuántas maneras conviven, cuál rinde más y dónde se pierde el tiempo.

Este sendero existe por una razón precisa. Si la organización de este campamento saliera por el sendero rápido, cada alero aprendería la manera de su persona, y el desorden quedaría automatizado: en vez de quince formas de hacer lo mismo, quince formas de hacer lo mismo a la velocidad de un agente. Aquí se mira antes de delegar.

<!-- standalone -->
Tiene un solo escollo, y es serio: el *consentimiento para observar*. Leer la comunicación de la gente exige su acuerdo, reglas claras sobre qué se mira y qué no, y asesoría legal propia de cada país. Atraviesa dos de las cinco condiciones previas que fija Wingmap, el alcance consentido y el marco legal, y sin cualquiera de las cinco el levantamiento no empieza. Hay además un límite que se debe conocer antes de salir: donde el trabajo no deja rastro digital — en terreno, en el teléfono de cada uno —, el mapa sale con huecos. Es **la discreta** — casi no le cambia el día a nadie — y la más barata para empezar. Entrega un mapa, no todavía un ahorro.
<!-- /standalone -->
<!-- libro
Tiene un solo escollo, y es serio: el *consentimiento para observar*. Leer la comunicación de la gente exige su acuerdo, reglas claras sobre qué se mira y qué no, y asesoría legal propia de cada país. Atraviesa dos de las cinco condiciones previas que fija el capítulo de Wingmap, el alcance consentido y el marco legal, y sin cualquiera de las cinco el levantamiento no empieza. Hay además un límite que se debe conocer antes de salir: donde el trabajo no deja rastro digital — en terreno, en el teléfono de cada uno —, el mapa sale con huecos. Es **la discreta** — casi no le cambia el día a nadie — y la más barata para empezar. Entrega un mapa, no todavía un ahorro.
/libro -->

### La elección

| Dolor | Pilar | Recorrido | Carácter |
|---|---|---|---|
| «Todo se hace a mano» | Personas | Delegación → Fábrica → Conocimiento → Coordinación → Mirador | La rápida |
| «Nuestros sistemas se quedaron atrás» | Sistemas | Fábrica → Conocimiento → Coordinación → Mirador → Delegación | La ambiciosa |
| «Decidimos a ciegas» | Datos | Conocimiento → Coordinación → Mirador → Delegación → Fábrica | La prudente |
| «Nos pesa la burocracia» | Gobierno | Coordinación → Mirador → Delegación → Fábrica → Conocimiento | La radical |
| «Cada quien a su manera» | Procesos | Mirador → Delegación → Fábrica → Conocimiento → Coordinación | La discreta |

<!-- standalone -->
El sendero se elige como Casos de Uso pide que se elija la estrategia del portafolio: **por contexto y no por ideología**. Ninguno es mejor en abstracto. Una organización puede reconocerse en dos dolores, y entonces pesa el que más le duele a quien decide.
<!-- /standalone -->
<!-- libro
El sendero se elige como este libro pide que se elija la estrategia del portafolio: **por contexto y no por ideología**. Ninguno es mejor en abstracto. Una organización puede reconocerse en dos dolores, y entonces pesa el que más le duele a quien decide.
/libro -->

Dos de los dolores se reconocen con preguntas que la serie ya trae. La de la primera etapa de IRIS — *¿si le pido a dos personas de áreas diferentes el mismo indicador, obtendré el mismo número?* — delata al que decide a ciegas. La del Estado Mayor en *La Organización en Tiempo Real* — *¿qué fracción del tiempo directivo de tu organización es puro transporte de información?* — mide lo que pesa la burocracia.

Cuando el dinero es poco, el sendero más barato que demuestre que esto funciona es también el que financia el siguiente. El éxito de una primera subida corta convence más que cualquier presentación.

---

## El Cortafuegos

Quien haya mirado desde abajo un cerro cuidado conoce la franja: una cinta despejada que lo cruza de lado a lado, a media altura, donde la ciudad da paso al bosque. Se llama cortafuegos. No lleva a ninguna cumbre, y está ahí para que lo que arde de un lado no pase al otro.

<!-- standalone -->
En la figura, cuatro de los cinco senderos hacen el tramo del Mirador a Delegación, y lo hacen por ahí. Ahí la organización deja de mirar un proceso y empieza a delegarlo, y la franja cumple la misma función que en el cerro: lo que se miró antes de cruzarla no pasa al otro lado, y lo que no se miró se propaga después a la velocidad de un agente. Ahí Wingmap cambia de modo, del pasivo al activo, en el orden que pide Wingmap. Mirar primero es el orden de estos cuatro senderos, y no es ir de a poco: el día que un puesto cruza la franja, delega entero. El quinto sendero, el de las personas, no pasa por ella: llega al Mirador al final y sube desde ahí.
<!-- /standalone -->
<!-- libro
En la figura, cuatro de los cinco senderos hacen el tramo del Mirador a Delegación, y lo hacen por ahí. Ahí la organización deja de mirar un proceso y empieza a delegarlo, y la franja cumple la misma función que en el cerro: lo que se miró antes de cruzarla no pasa al otro lado, y lo que no se miró se propaga después a la velocidad de un agente. Ahí Wingmap cambia de modo, del pasivo al activo, en el orden que pide su capítulo. Mirar primero es el orden de estos cuatro senderos, y no es ir de a poco: el día que un puesto cruza la franja, delega entero. El quinto sendero, el de las personas, no pasa por ella: llega al Mirador al final y sube desde ahí.
/libro -->

---

## Por Rebanadas

El error más común al leer la figura es creer que cada refugio se termina para toda la organización antes de pasar al siguiente. Así se recorre una flecha, y así se llega a los proyectos de tres años sin un resultado a la vista.

La montaña se sube **por rebanadas**: se toma un proceso, de punta a punta, y se lo lleva por el sendero completo. Después se abre el siguiente. La primera cordada llega pronto a su primer refugio, y deja lo que más falta le hace a la segunda: equipo probado, gente que ya confía y dinero.

Es pariente de la disciplina del portafolio, que pide atacar el nivel actual más uno. Y tiene una sola condición, que pertenece a la primera página de cualquier plan: el refugio Conocimiento se diseña con un modelo común desde la primera rebanada que lo toque: la semántica del sector se adopta una vez, aunque los datos se reúnan por partes. Si cada proceso arma sus datos por su cuenta, la segunda cordada encuentra un vivac improvisado donde esperaba un refugio.

La regla vale también dentro del proceso: cuando lo que se delega es el trabajo de personas, cada puesto entra completo.

---

## El Método

El sendero dice por dónde se sube. El método dice cómo: tres reglas, dos maneras de delegar y cinco pasos. Es la recomendación de quien escribe y sale de su experiencia, no de una medición. Las reglas y las maneras de delegar valen igual en los cinco senderos. Los pasos también son los mismos, y cada sendero los da en su propio orden.

### ¿Por qué no «poco a poco»?

Lo primero que casi cualquiera propone es ir de a poco: que el agente al principio solo mire, después sugiera, más adelante haga lo más simple, y que se le suelte trabajo a medida que se gana la confianza. Suena prudente. En la experiencia de quien escribe, termina en abandono.

La persona sigue pudiendo hacer el trabajo ella misma, y lo hace. Nunca termina de confiar en el agente, acaba haciéndolo siempre ella, y lo abandona.

Ir de a poco supone que primero se confía y después se delega. En esa experiencia ocurre en el orden contrario: la confianza sale de haber delegado.

### Las tres reglas

**La persona decide y la entia ejecuta.** Desde el primer día. El trabajo lo hacen entre las dos, y ninguna lo hace sola. Las pantallas de siempre le quedan a la persona para revisar, y para una emergencia.

**Nadie hace sin estar habilitado.** Una entia empieza cuando puede hacer, en cada sistema, todo lo que ese trabajo pide, según una lista escrita de antemano, con permisos escritos y registro de lo que hace. Es la regla que hace segura a la primera, y descansa en la identidad que trae el taller.

**Un proceso completo a la vez.** Es la subida por rebanadas, llevada hasta el puesto de trabajo: cuando lo que se delega es el trabajo de personas, cada puesto entra completo. Si a la entia le falta la entrada a un solo sistema, su persona vuelve a la pantalla por eso, y termina volviendo por todo.

Las tres descansan en una distinción: hacer no es decidir. El trabajo se delega desde el primer día. Las decisiones tienen otra regla. Cuáles le pasa una persona a su propio alero lo decide ella, salvo las atribuciones indelegables o intransferibles de su cargo. Las que la organización delega en entias pasan en el último tramo, una por una y con evidencia. Y lo que no se puede deshacer, como mover dinero o cerrar un contrato, lo ejecuta la entia cuando la persona lo autoriza, mientras no se le haya delegado también esa decisión.

### ¿Y el trabajo que no es de una sola persona?

La primera regla describe la **dupla**: una persona y su alero. Sirve para el trabajo de una persona. Hay trabajo que no es de una sola: la coordinación de un área, un sistema que reemplaza a otro, una decisión que la organización delega en una entia. Para ese trabajo, que pasa entero de personas a entias, el método tiene una segunda manera de delegar, la **sombra**.

En la sombra las personas siguen haciendo el trabajo como siempre. Las entias lo hacen en paralelo y sin efecto: lo que preparan no se usa. Un órgano distinto de quienes hacen el trabajo compara los dos resultados, y con esa evidencia se decide cuándo la ejecución pasa a las entias.

| | La dupla | La sombra |
|---|---|---|
| ¿Qué se delega? | El trabajo de una persona, que sigue decidiendo | La ejecución completa de un trabajo |
| ¿Cuándo? | Desde el primer día | Cuando se decide el traspaso, con evidencia |
| ¿Quién juzga? | La persona, que trabaja con su alero | Un órgano distinto de quienes hacen el trabajo; la decisión es de quien tiene la autoridad |

La sombra tampoco es ir de a poco. Ir de a poco falla porque la misma persona hace el trabajo, juzga al agente y decide cuándo soltarlo. En la sombra esos tres papeles están separados. Quien hace el trabajo no tiene una entia a su cargo, así que no puede abandonarla. Quien juzga no hace el trabajo. Y el traspaso no es gradual: el día que se decide, el trabajo pasa entero.

Dónde se usa cada manera lo da el sendero que elige quien aplica el método, y no una regla general. Cada sendero usa las dos en su orden: quien sube por la Delegación empieza por la dupla; quien sube por la Coordinación empieza por la sombra, antes de que la coordinación pase a las entias. En la Fábrica, la sombra es lo nuevo corriendo junto al sistema que va a reemplazar. Y en el último tramo, por cualquier sendero, pasan por ella las decisiones que la organización delega en entias.

El método fija solo tres cosas:

- Lo que una persona le pasa a su propio alero lo decide ella, salvo las atribuciones indelegables o intransferibles de su cargo. Ahí no hay sombra. Una atribución indelegable no la pasa la persona: si la organización quiere que la ejerza una entia, va por la sombra y decide quien dio la autoridad.
- Donde se usa la sombra, evalúa alguien distinto de quien hace el trabajo observado, y decide quien tiene la autoridad.
- Si un trabajo nace hecho por entias, no hay con quién comparar: se mide directamente cómo opera, y también ahí uno evalúa y otro decide.

### ¿Quién evalúa y quién decide?

Quien evalúa no es quien decide.

Evalúa Recursos Cognitivos: junta la evidencia y la presenta. Mientras esa área no exista, lo hace Recursos Énticos.

Decide quien tiene la autoridad que se delega, porque nadie delega lo que no es suyo. Cuando se trata de una atribución indelegable de la misma persona que hace el trabajo, decide quien se la dio a ella: en la sombra nunca decide quien está siendo observado.

La evidencia se mira en el gemelo digital de la operación, donde lo hay. La sombra la reúne, y el gemelo la muestra. Mientras no hay gemelo digital, la evidencia se mira en el registro que la propia sombra va llevando. Ese registro es el comienzo del gemelo.

El método no fija si las personas observadas saben que hay una sombra. Lo decide quien lo aplica.

### ¿Con qué vara se compara?

Depende de qué se traspasa. En un sistema que reemplaza a otro, como el que calcula la factura, el resultado tiene que ser el mismo, y toda diferencia se explica: o es un error del nuevo o lo era del viejo. En un trabajo o una decisión se compara el resultado, no el camino. En los dos casos la sombra muestra la comparación, y cuánto basta lo decide quien tiene la autoridad.

### ¿Cómo trabaja la dupla?

Esta manera de trabajar es **Wingworking**. Al principio el alero no sabe qué hacer: hace lo que su persona le instruye. Lo que cambia desde el primer día es otra cosa: el alero se convierte en sus ojos, sus oídos y sus manos. Lee por ella lo que hay en los sistemas, recibe por ella lo que llega y ejecuta por ella lo que decide.

Se entiende mejor mirando una mañana de la primera semana. Elena lleva los pagos a proveedores de una distribuidora. Su día empezaba abriendo el sistema contable, el correo, la página del banco y dos planillas. Hoy abre una conversación.

—¿Qué llegó anoche?

—Treinta y ocho facturas —responde su alero.

—Una factura está completa si trae el número de la orden de compra, el visto de bodega y los datos del banco. Revísalas.

—Treinta y tres están completas. A tres les falta la orden de compra, y dos traen una cuenta distinta de la que tenemos registrada.

—Deja listas las completas para el pago del viernes. A los tres sin orden, escríbeles y pídesela. Las dos de la cuenta cambiada déjamelas: a esos proveedores los llamo yo.

—Listas, y los tres correos salieron. ¿Los quieres ver?

—Uno, para ver cómo quedó. Bien. Ahora cruza los pagos de ayer con el banco.

—Calzan todos menos uno. A un proveedor se le pagó dos veces la misma factura.

—Descuéntaselo de la próxima, y avísale. Y hazme el resumen de la semana para la reunión, una página.

Elena no abrió el sistema contable, ni el correo, ni la planilla. Todo eso se usó, y lo usó su alero. Ella puso lo que él todavía no tiene: qué es una factura completa, a quién se le escribe, a quién se lo llama y qué se hace con un pago doble.

Con los meses cambia quién habla primero. El alero ya vio cómo decide Elena, y en vez de esperar la instrucción le trae el caso con sus salidas:

—Hay un pago doble. Puedo descontarlo de la próxima factura, que es lo que hiciste las últimas seis veces, o pedir la devolución. Te recomiendo descontarlo.

—Dale.

Al principio la persona instruye. Después elige, o acepta lo que le recomiendan. **En las dos etapas decide ella y ejecuta su alero**, y por eso esto no es ir de a poco: lo que crece es cuánto aporta el alero a la decisión, y no cuánto hace.

Por eso también el método pide una entia y no se sostiene con un agente suelto. Lo que el alero vivió con su persona tiene que seguir siendo suyo aunque mañana corra sobre otro modelo, y la evidencia de la sombra tiene que quedar a nombre de alguien identificable. Las dos cosas piden una historia que no dependa de la herramienta. A un agente suelto no se le puede atribuir lo que hace, y no hay a quién delegarle una decisión.

### Los cinco pasos

Cada paso lleva una letra y no un número, porque el orden lo pone el sendero: **D**iagnosticar, **F**ormar, **H**abilitar, **O**perar y **M**edir. Dos cosas no cambian nunca: habilitar va antes que operar, y se cierra midiendo. Aquí están contados como los da el sendero de las personas.

**D · Diagnosticar.** Se elige el proceso y, dentro de él, el puesto por el que se empieza. Se mide lo que ya se mira, antes de tocar nada. Y se hace una lista de todo lo que ese puesto abre en un día: el sistema principal es lo obvio, y cuentan también el correo, la mensajería, las planillas y el portal del banco. Para cada uno se averigua si una entia puede tener ahí una entrada propia, y si por esa entrada puede hacer y no solo leer. Sin esa lista no hay manera de estimar cuánto va a costar ni cuánto va a tardar.

**F · Formar.** No todos necesitan lo mismo. El grupo que promueve el cambio, que son pocas personas, se forma a fondo, porque tiene que poder decidir. Los demás necesitan entender qué va a pasar y por qué, y para eso basta con poco.

**H · Habilitar.** Es el paso del que dependen los demás, y su centro es la seguridad, que aquí es lo que permite que las entias trabajen. Habilitar a una entia es darle tres cosas en cada sistema: una entrada propia, en lo posible hecha para ella y no la pantalla que usa la gente; una identidad con permisos que nunca exceden los de su persona; y un registro de todo lo que hace. Hay que averiguar además dónde viven los controles de cada sistema. Los que están en el sistema mismo valen igual para la entia. Los que solo están en la pantalla, ella no los ve, y hay que ponerlos en su entrada. Las entradas se prueban antes de la primera persona, en los dos sentidos: que la entia pueda lo que debe, y que se le niegue lo que no debe.

**O · Operar.** Se arranca con dos o tres personas del mismo puesto. No es ir de a poco: son pocas, y cada una entra entera, con todo su trabajo. Están ahí para encontrar lo que se pasó por alto: la entrada que nadie mencionó, la que funciona a medias, el permiso que sobra o que falta. Las demás personas del puesto se suman cuando pasa una semana sin que ninguna haya tenido que volver a su pantalla por algo que su alero no podía hacer.

**M · Medir.** Se vuelve a los números del diagnóstico y se agrega uno, que avisa antes que los demás: **cuánto trabajo se sigue haciendo a mano**. La hipótesis de quien escribe es que, si a una persona le sube, está abandonando a su alero; conviene atenderlo esa semana. Con los números a la vista se decide qué puesto sigue, o qué proceso.

### ¿Cómo se dan los pasos en cada sendero?

| Sendero | Primer refugio | Orden de los pasos | ¿Por qué en ese orden? |
|---|---|---|---|
| Personas | Delegación | D → F y H a la vez → O → M | La gente se forma mientras se abren las entradas |
| Sistemas | Fábrica | D → H → F → O → M | A especificar se aprende con el taller andando |
| Datos | Conocimiento | D → H → O → F → M | La gente se forma cuando ya hay a qué preguntarle |
| Gobierno | Coordinación | F → D → H → O → M | Empieza por quien gobierna: sin su mandato no hay sendero |
| Procesos | Mirador | H → O → D → F → M | Primero el permiso para mirar; el diagnóstico sale de ahí |

La **F** marca cuándo se forma a quienes van a trabajar de otra manera. En los senderos donde va después de operar, el grupo que promueve el cambio se forma antes de habilitar, porque decide desde ahí. El orden no es lo único que cambia: cada sendero le da a los pasos su propia materia.

En el sendero de las **personas** pesa más habilitar. Hay tantas entradas como sistemas abre el puesto, y una sola que falte devuelve a la persona a su pantalla.

En el de los **sistemas**, el diagnóstico no mira un puesto: elige qué parte de qué sistema conviene sacar primero, y qué tiene que cumplir lo que la reemplace. Habilitar es levantar los ambientes donde los agentes construyen, las pruebas que corren solas y la manera de volver atrás. Al operar, la persona decide qué se necesita y contra qué pruebas se juzga, y los agentes construyen. Se mide cuánto tarda un cambio desde que se pide hasta que funciona, y cuántos hubo que deshacer.

En el de los **datos** se diagnostica con preguntas: las que la dirección hace y nadie contesta en el día. Habilitar tiene menos riesgo, porque los agentes solo leen de las fuentes, y pide más acuerdo, porque el modelo común lo pactan personas. Al operar, los agentes reúnen y limpian sin cambiarle el trabajo a nadie, y una persona decide qué fuente entra y cuándo un dato se da por limpio. Se mide cuánto tarda una pregunta en tener respuesta, y cuántas veces dos áreas traen cifras distintas.

En el del **gobierno** se forma primero a los que gobiernan, porque nadie da un mandato sobre algo que no entiende. Diagnosticar es dibujar los compromisos y por cuántas manos pasa una noticia hasta llegar a quien decide. Habilitar es dejar escrito ese registro, y quién puede decidir qué. Se opera en sombra, y con un área completa, porque lo que cambia es cómo se coordinan todos. Se mide cuántos días tarda una noticia en llegar a quien decide.

En el de los **procesos**, habilitar es un permiso: el acuerdo de la gente y las reglas de qué se mira. Al operar, los agentes leen los rastros del trabajo y nadie deja lo que está haciendo. El diagnóstico es el resultado: cuántas maneras conviven, y cuál se queda. Recién entonces hay una sola manera que enseñar. Se mide cuántas siguen conviviendo.

---

## El Campamento Alto y el Último Tramo

Todos los senderos se juntan en el **campamento alto**. Quien llega ahí tiene en pie los cinco refugios para al menos un proceso: datos que responden, el trabajo a la vista, los aleros trabajando, las reglas escritas y una fábrica que produce las piezas cuando hacen falta.

Juntos, los cinco sostienen lo que MOTOR exige para su nivel 4: un **gemelo digital de la operación**. MOTOR lo llama Digital Twin Descriptivo, un modelo sincronizado en tiempo real que los agentes consultan como fuente de verdad. Para tenerlo no hace falta un sexto refugio. En algunas industrias su núcleo ya existe — en telecomunicaciones, dice MOTOR, los sistemas de soporte a la operación ya lo son en lo esencial —, y eso no exime de los refugios: ellos le agregan lo que ningún sistema trae, que es cómo viaja de verdad el trabajo, quién puede tocar qué, y los agentes que lo mantienen al día.

En el campamento alto todo se ve en vivo, y de ahí viene su lugar en la montaña. El último tramo consiste en delegar, y nadie delega bien a ciegas. La entia decide sobre el gemelo, y la persona audita sobre el mismo gemelo. La evidencia con que se abre la perilla se reúne en la sombra y se mira en él. En los términos de MOTOR, ese proceso está en el umbral del nivel 4, y la organización llega a ese nivel cuando lo mismo vale para su operación completa. A medida que el tramo avanza, el gemelo pasa de describir a anticipar, y de la operación a la organización entera, como MOTOR lo detalla.

Desde ahí la cumbre parece cerca, y es el trecho que más tarda.

El tramo que queda es el de la **autoridad delegada**. Quien viene de construir espera que el tramo final sea de obras, y es de delegación: las decisiones que tomaban personas pasan a entias, de a una, por tipo. Cuáles le pasa una persona a su propio alero lo decide ella. Las que delega la organización pasan por la sombra: la entia decide en paralelo y sin efecto, Recursos Cognitivos junta la evidencia y la presenta, y quien tiene la autoridad que se delega decide el traspaso. Eso no se acelera con presupuesto.

### La regla y sus dos corolarios

Todo el tramo descansa en una regla: **la autoridad se delega, no se transfiere**. Quien delega conserva lo que delegó: puede revisarlo y puede retirarlo, y quien recibe responde ante él.

La primera consecuencia: como la autoridad se delega, **se puede delegar toda**. Nada en la naturaleza de una entia le pone techo a lo que puede decidir u operar. Las entias van a tomar decisiones y a operar organizaciones enteras, y un itinerario que se detuviera antes describiría un camino a medias.

La segunda: como no se transfiere, **quien la delegó decide hasta dónde**. La autonomía de las entias tiene el techo que le fijan quienes gobiernan la organización: sus dueños y, por ellos, su directorio. Debajo de ese techo está la perilla, que es cuánto decide hoy cada entia. El techo se fija por decisión, y puede fijarse alto desde el primer día. La perilla nunca pasa por encima del techo, y se puede cerrar cuando se quiera. Este libro recomienda abrirla con evidencia: decisión por decisión, con la que reúne la sombra.

La herramienta con que se fija ese techo tiene un nombre que las organizaciones ya usan con su gente: **atribuciones**. Un cargo tiene atribuciones: qué puede decidir solo, hasta qué monto, en qué casos tiene que consultar y a quién. A una entia se le fijan de la misma manera, y junto con ellas rigen las políticas de la organización, igual que rigen para cualquiera que trabaja en ella. Las atribuciones no prevén cada caso. Dan el margen dentro del cual se confía en el juicio de quien decide.

**Delegar no descarga a quien delega**: sigue respondiendo por lo que delegó. Quien recibe responde ante quien le delegó, aunque reparta el trabajo entre otras entias. A una entia se le puede asignar una responsabilidad, porque se sabe quién es, qué se le encargó y qué hizo, y porque lo que hizo tiene consecuencia para ella. Por una pieza sin identidad propia responde quien la usa. Ante la ley, ante los clientes y ante el regulador responde hoy la organización y, por ella, personas: las que la gobiernan o las que ellas nombran. Lo que cada entia puede decidir es una atribución que se da o se retiene. El capítulo 9 de *La Organización en Tiempo Real* desarrolla esta regla.

### Un caso para verlo entero

El gobierno de una organización así no hay que inventarlo. Existe desde hace mucho: una junta directiva, que responde ante los dueños y ante la ley, y una gerencia general, que opera y responde ante la junta.

Una persona constituye una organización y preside su junta. Nombra gerente general a una entia y le fija sus atribuciones: operar la organización completa. La representación ante la ley queda en una persona, como cada país lo exija. Esa entia delega a su vez en otras — una lleva las finanzas, otra la operación, otra la relación con los clientes —, cada una con atribuciones que no exceden las de quien se las dio. La junta hace lo que hace toda junta: fija el mandato, pide cuentas, audita, y puede cambiar las atribuciones de esa gerencia o remover a quien la ejerce.

En ese caso están los dos corolarios. Lo operativo se delegó entero, y el techo sigue en manos de quien constituyó la organización. La delegación va en cadena, de la persona a la entia y de la entia a otras entias, y la regla vale en cada eslabón: se delega, no se transfiere, y nadie delega más de lo que recibió.

Ese es el techo más alto, y no todas las organizaciones van a querer fijarlo ahí. Otra puede preferir que cada gerencia siga en una persona y que las entias decidan solo lo rutinario. Las dos están en la misma montaña, y las distingue dónde fijó cada una el techo y hasta dónde abrió la perilla.

### Los tres hitos

La perilla se abre decisión por decisión, y cada decisión pasa entera el día que se decide su traspaso. El tramo tiene tres hitos.

<!-- standalone -->
El primero es **aprobar solo las excepciones**. En el campamento alto los agentes ya se coordinan y proponen, y un grupo de personas aprueba cada cosa. Con este hito, las entias deciden lo rutinario de la operación dentro de reglas escritas, cada tipo de decisión después de su sombra, y a las personas les llega solo lo que se sale de lo previsto. Con este hito un proceso cruza al nivel 4 de MOTOR, que a juicio de quien escribe es el de mejor balance entre retorno, riesgo e inversión; MOTOR no lo mide.
<!-- /standalone -->
<!-- libro
El primero es **aprobar solo las excepciones**. En el campamento alto los agentes ya se coordinan y proponen, y un grupo de personas aprueba cada cosa. Con este hito, las entias deciden lo rutinario de la operación dentro de reglas escritas, cada tipo de decisión después de su sombra, y a las personas les llega solo lo que se sale de lo previsto. Con este hito un proceso cruza al nivel 4 de MOTOR, que a juicio de quien escribe es el de mejor balance entre retorno, riesgo e inversión; MOTOR no lo mide.
/libro -->

El segundo es **reordenar los cargos**. El trabajo que era transporte deja de existir, y cada persona que lo hacía pasa al destino que se le declaró de antemano. Ningún trabajo se retira sin haber pasado por la sombra. En la figura, este hito está en la bajada de la cresta: la organización pierde altura antes de volver a ganarla. Quien subió por el sendero del gobierno llega con este hito adelantado, porque declaró el destino de cada gerente el primer día. Aquí queda alcanzado, en su estructura, lo que *La Organización en Tiempo Real* llama la organización inteligente: la autoridad en las personas, el transporte en los agentes, y la gente en el borde, donde está la acción.

El tercero es que **las entias deciden dentro de sus atribuciones y las personas auditan**. Ya no se trata de lo rutinario, sino de decisiones que antes eran de un cargo — presupuesto, asignación, relación con los clientes — y, hasta donde las atribuciones lo permitan, de las de la organización. *La Organización en Tiempo Real* ya describe esa figura para una persona: el representante con delegación, que decide y ejecuta dentro de sus atribuciones mientras la persona revisa y puede revertir. El tercer hito la lleva a la organización.

De ahí sale una consecuencia: un proceso puede correr de punta a punta sin que intervenga una persona, y una organización puede operar así. Las personas están antes, cuando fijan las atribuciones. Están en la excepción, cuando una entia encuentra un caso que excede las suyas y lo eleva. Y están después, cuando auditan lo decidido.

### El último tramo en los otros libros de la serie

*La Organización en Tiempo Real* describe una organización inteligente que no quita ninguna capa de autoridad, con liderazgo, juicio, firma y mentoría en las personas. La autoridad nace en quienes gobiernan la organización, y por eso ninguna capa se quita; su ejercicio puede delegarse, y por eso una entia puede decidir. Aquel libro describe la organización que llegó al segundo hito habiendo delegado solo lo rutinario: el punto desde el que se sigue abriendo la perilla, y el lugar donde muchas van a querer quedarse. El techo lo pone cada una.

El Estado Mayor conserva su frontera a cualquier altura: prepara la decisión entre personas y no la toma. Las entias que deciden son las que recibieron atribuciones para hacerlo. Lo que coordina a las personas sigue sin decidir por ellas.

MOTOR tampoco le pone techo a esta cumbre. Su nivel 4 es el campamento alto vuelto práctica diaria. Los que siguen describen lo que se puede hacer a medida que se abre la perilla: anticipar, gestionar la organización y, en el extremo, participar en su estrategia. Los dos últimos son autoridad delegada, con atribuciones, por alguien que responde. El caso de la junta y el gerente general corresponde, en esos términos, a su nivel 6.

### Lo que se sabe de este tramo

Que se pueda delegar todo no dice a qué ritmo conviene. El techo lo fija quien gobierna la organización y el ritmo lo fija la evidencia, y ninguno se salta al otro. Una organización que nace hoy puede darse desde el primer día el techo más alto. Llegar a él le toma lo que la evidencia tarde: los niveles de MOTOR los va alcanzando al abrir la perilla.

Sobre este tramo hay un testimonio temprano, y viene de la misma fuente que *La Organización en Tiempo Real* cita como convergencia independiente. En *From Hierarchy to Intelligence*, Jack Dorsey y Roelof Botha escriben que Block está «*in the early stages*» de reemplazar lo que hace la jerarquía, y que partes de ese intento «*will likely break before they work*». Block había reducido su plantilla de golpe pocas semanas antes de ese ensayo, y Dorsey contó después que habían dejado una reserva de gente por si se equivocaban, y que se equivocaron: «*we built in some buffer in case we made mistakes — which we did*».

El itinerario toma de ese caso la tesis y la advertencia, y no la manera. Propone lo contrario del golpe: abrir la perilla cuando la sombra muestra que se puede y quien tiene la autoridad lo decide, conservar por un tiempo la capacidad de volver atrás, y retirar esa red cuando lo digan las mediciones y no el calendario.

---

## Las Guías de Ruta

El itinerario es el mismo en cualquier industria. El vocabulario con que se levanta cada refugio es de cada una, y casi siempre existe ya: son los estándares del sector. *La muerte del software como lo conocemos* los señala como lo que separa un sistema propio de un callejón sin salida — los del TM Forum en telecomunicaciones, BIAN e ISO 20022 en banca, ACORD en seguros, HL7 FHIR en salud —, y Data Canon ya pide adoptar de ellos la semántica en vez de inventarla.

Por eso, para una industria, el itinerario se traduce a una **guía de ruta**: un documento breve, que se lee solo, con el dolor, el destino, la montaña, los senderos y una parte propia del sector, donde cada refugio aparece con los nombres que esa industria ya usa.

---

## ¿Qué no afirma este itinerario?

Un mapa de un terreno nuevo tiene que decir hasta dónde llegó quien lo dibujó.

Nadie ha recorrido ninguno de estos senderos hasta la cumbre. Hay organizaciones con uno o dos refugios en pie; ninguna que conozcamos llegó al final por ninguno de los cinco. Los órdenes, los escollos y el carácter de cada sendero son hipótesis de trabajo: salen de la experiencia de quien escribe y de casos públicos, no de una muestra. El método — las tres reglas, la dupla, la sombra y los cinco pasos — sale de la misma experiencia: que ir de a poco termina en abandono es lo que vio quien escribe, y no una medición. Y el último tramo es el menos conocido de todos, porque lo que se sabe de él viene, sobre todo, de quienes lo intentaron de golpe.

Tres hallazgos debilitarían la tesis de este capítulo. Que una organización llegue al campamento alto sin haber levantado alguno de los cinco refugios. Que se muestre que el orden no importa, y que todos los senderos cuestan lo mismo. O que el último tramo resulte corto para quien llega con sus refugios en pie. Cualquiera de los tres obligaría a redibujar la montaña.

Que una organización entera pueda operar con agentes, dentro de las atribuciones que le fije quien la gobierna, es una posibilidad que este capítulo sostiene y un caso que todavía no ha visto. Nada de esto cambia lo que cada país exige para representar a una organización ante la ley: esa representación sigue en las personas que responden por ella. Y las correspondencias con los niveles de MOTOR y las etapas de IRIS son lecturas de este capítulo, no afirmaciones de esos modelos.

---

## ¿Cómo usar este itinerario?

1. **Ubicarse primero.** IRIS y MOTOR dicen dónde está la organización, y el itinerario no los reemplaza. Qué hay que construir no hace falta averiguarlo: es lo mismo para todas.
2. **Nombrar el dolor**, con las palabras de quien dirige. Si la organización se reconoce en dos, pesa el que más le duele a quien decide.
3. **Salir por el sendero de ese dolor**, y levantar a fondo su primer refugio.
4. **Llevar el equipo completo**: el taller, la *Trust Infrastructure* y Recursos Énticos. El equipo se carga con gente propia o con sherpas; la función es siempre de la organización.
5. **Subir por rebanadas**: un proceso de punta a punta antes de abrir el siguiente, cada puesto completo, con un modelo común de datos desde la primera rebanada que toque el refugio Conocimiento.
6. **Dar los cinco pasos en el orden del sendero.** Habilitar va antes que operar, y se cierra midiendo.
7. **Delegar desde el primer día, no de a poco.** La persona decide y su alero ejecuta.
8. **Mirar antes de delegar.** Quien sale delegando levanta el Mirador antes de subir al campamento alto.
9. **En el campamento alto, cambiar de ritmo.** El último tramo avanza con evidencia, y no con presupuesto.
10. **Fijar las atribuciones**, y abrir la perilla decisión por decisión: cada decisión que delega la organización pasa por la sombra, la evalúa Recursos Cognitivos y la decide quien tiene la autoridad que se delega. Hasta dónde llega la autonomía lo decide quien gobierna la organización.

---

<!-- standalone -->
AURA presenta el camino agentivo como una dirección: de la organización en línea a la organización en tiempo real, del saber al hacer. Esta especificación le da forma. Cada organización sabe de dónde sale, qué va a construir y en qué orden, qué le va a costar y en qué punto se va a encontrar con las demás.
<!-- /standalone -->
<!-- libro
En las primeras páginas de este libro, el camino agentivo es una dirección: de la organización en línea a la organización en tiempo real, del saber al hacer. En las últimas tiene forma. Cada organización sabe de dónde sale, qué va a construir y en qué orden, qué le va a costar y en qué punto se va a encontrar con las demás.
/libro -->

La cumbre es la misma para todas. El sendero es el de cada una.

---

## Vista Rápida: Los Cinco Refugios

*Tabla de consulta rápida; el detalle de cada refugio vive en su sección.*

| Pilar | Refugio | ¿Qué queda en pie? | Se apoya en |
|---|---|---|---|
| Personas | Delegación | Cada persona delega en su alero | Wingworking · MOTOR 2→3 |
| Sistemas | Fábrica | Los agentes forjan, sin personas en la línea, las piezas con que trabajan | *La muerte del software como lo conocemos* · *AgencyDomains* |
| Datos | Conocimiento | La organización pregunta y un agente responde | Data Canon · IRIS 4→5 |
| Gobierno | Coordinación | Quién decide qué, y los compromisos | El Estado Mayor de *La Organización en Tiempo Real* |
| Procesos | Mirador | El trabajo real, a la vista | Wingmap, modo pasivo |

---

## Glosario del capítulo

- **Agente suelto** — un agente sin identidad ni historia propias. Puede recordar y aprender, pero eso vive en su herramienta y en su modelo: si se cambian, es otro agente. Lo que hace no se le puede atribuir, y responde quien lo usa.
- **Alero** (o alera) — la entia de una persona: trabaja con ella y recibe las tareas que ella le delega, con permisos y atribuciones que nunca exceden los suyos. Es el *wingman* de Wingworking.
- **Atribuciones** — lo que una entia puede decidir sola, hasta dónde y en qué casos debe elevar la decisión. Se fijan como las de un cargo, y con ellas quien gobierna la organización le pone techo a la autonomía.
- **Autoridad delegada** — el último tramo: las decisiones se delegan en entias, de a una, y las que delega la organización, cada una después de su sombra; quien delega sigue respondiendo por lo que delegó. Se puede delegar toda, y quien la delegó puede limitarla o retirarla.
- **Campamento alto** — el punto donde se juntan los cinco senderos. Ahí los cinco refugios sostienen el gemelo digital de la operación: todo se ve en vivo. Para ese proceso, umbral del nivel 4 de MOTOR.
- **Campamento base** — el punto de partida de un sendero. Lleva el nombre de un dolor.
- **Cortafuegos** — el tramo del Mirador a Delegación, que comparten cuatro senderos: el paso de mirar un proceso a delegarlo.
- **Cumbre** — la organización en tiempo real, plena. La inteligencia artificial decide y opera, hasta donde se lo fijan las personas que la gobiernan.
- **Dupla** — una persona y su alero. Desde el primer día ella decide y él ejecuta; con los meses él trae la recomendación y ella elige. La juzga ella, porque trabaja con él.
- **Entia** (f.; pl. *entias*) — forma breve de *entidad de IA*; se pronuncia EN-tia y se escribe en minúscula. Un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. La palabra no afirma que piense, sienta ni sea persona. *Éntico* es el adjetivo de *entia* («lo humano y lo éntico»). No viene de *agéntico* ni es sinónimo de *agentivo*. La define *La Organización en Tiempo Real*.
- **Entidad de IA** — la forma completa de *entia*.
- **Escollo** — un tramo difícil propio de un sendero: de entrada, por el pilar por el que empieza, o de orden, por el recorrido que eligió.
- **Fábrica** — los agentes de la organización forjando, sin personas en la línea, las piezas con que trabajan. Vista desde la organización, una fábrica de software propia.
- **Gemelo digital de la operación** — el modelo de la operación, sincronizado en tiempo real, que los agentes consultan como fuente de verdad. Es el Digital Twin Descriptivo de MOTOR; en este itinerario, los cinco refugios lo completan y lo mantienen vivo. Nombra un modelo de la operación, nunca a un agente.
- **Habilitar** — darle a una entia, en cada sistema que su trabajo usa, una entrada propia, una identidad con permisos que no exceden los de su persona y registro de lo que hace.
- **Hito** — cada una de las tres marcas del último tramo.
- **Paso** — cada uno de los cinco del método: diagnosticar, formar, habilitar, operar y medir. Cada sendero los da en su orden; habilitar va siempre antes que operar, y se cierra midiendo.
- **Perilla** — cuánto decide hoy una entia, por debajo del techo que fijan quienes gobiernan la organización. Se puede cerrar cuando se quiera. Este libro recomienda abrirla con evidencia: decisión por decisión, con la que reúne la sombra.
- **Pilar** — una de las cinco cosas sobre las que se sostiene una organización: personas, sistemas, datos, gobierno y procesos. No son los cinco pilares de la *Trust Infrastructure* de *AgencyDomains*, que nombran lo que hace confiable a un agente.
- **Rebanada** — un proceso llevado de punta a punta por el sendero completo.
- **Recursos Cognitivos** — el área que responde por las capacidades de todos los que trabajan en la organización, personas y entias: de dónde vive cada paso del ciclo, en cada trabajo, y de que quien lo recibe pueda ejercerlo. Tiene dos lados, Recursos Humanos y Recursos Énticos, y es el órgano que evalúa en la sombra; mientras el área no existe, evalúa Recursos Énticos. «Recursos» nombra a la función, y no a quienes atiende. La define *La Organización en Tiempo Real*.
- **Recursos Énticos** — el lado de Recursos Cognitivos que atiende a las entias: selección, cargo, evaluación, cambio y baja. No les enseña el oficio: responde de que la entia que llega a un cargo pueda ejercerlo. Nace dentro del primer proyecto y trabaja en paralelo con Recursos Humanos.
- **Recursos Humanos** — el lado de las personas. Suyo, y solo suyo, es el sueldo, la salud, el descanso, la ley laboral y la vida fuera del trabajo.
- **Refugio** — la capacidad que queda construida en un pilar: Delegación, Fábrica, Conocimiento, Coordinación, Mirador.
- **Sendero** — el orden en que una organización recorre los refugios. Lo decide su dolor.
- **Sherpas** — quienes llevan el equipo de la subida cuando la organización no lo carga sola. Conocen la montaña; lo construido queda de la organización.
- **Sombra** — la manera de delegar un trabajo que pasa entero de personas a entias. Las personas lo siguen haciendo como siempre; las entias lo hacen en paralelo y sin efecto. Recursos Cognitivos compara los dos resultados y presenta la evidencia; decide el traspaso quien tiene la autoridad que se delega, y ese día pasa entero. Es la compuerta antes de retirar un trabajo humano, de reemplazar un sistema o de abrir la perilla.
- **Taller** — el equipo con que sube cualquier sendero: una fábrica básica con personas en la línea, más la *Trust Infrastructure*.
- **Techo** — hasta dónde puede llegar la autonomía de las entias en una organización. Lo fijan quienes la gobiernan, por decisión.
- **Wingworking** — la manera de trabajar de la dupla. El método recomienda que la persona decida y su alero ejecute desde el primer día.

---

## Referencia Cruzada

La Montaña es el itinerario de **AURA**: ordena las capacidades que miden **IRIS** y **MOTOR**, levanta dos de sus refugios con **Data Canon** y **Wingmap**, y parte del primer paso que elige el portafolio de **Casos de Uso**. La cumbre que dibuja — la organización en tiempo real — es la que *La Organización en Tiempo Real* describe por dentro; las piezas que forja la Fábrica y las atribuciones que recibe cada entia son las que *AgencyDomains* especifica.

<!-- standalone -->
La visión fundacional de la arquitectura se encuentra en: *Visión de AURA — Arquitectura Unificada de Referencia Agentiva* (ultraBASE, Febrero 2026).
<!-- /standalone -->
<!-- libro
La visión fundacional de la arquitectura es la Introducción de este libro.
/libro -->

---

## Referencias

- Dorsey, J. y Botha, R. *From Hierarchy to Intelligence*. Block, 31 de marzo de 2026. <https://block.xyz/inside/from-hierarchy-to-intelligence>

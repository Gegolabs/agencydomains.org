---
título: La muerte del software como lo conocemos — Manifiesto canónico para agentes
edición: Segunda edición · v2.1 · Diciembre 2026
fuente_canónica: libro-muerte-del-software-v2.1 (libro humano)
licencia: GFDL v1.3
audiencia: agentes que deben razonar sobre construir o comprar sistemas en la era agentiva, y sobre cómo se hace confiable lo que se construye con agentes
estado: v2.1 — segunda edición, la de la serie; referencias estables desde la v1.0
---

# La muerte del software como lo conocemos — Manifiesto canónico para agentes

> Extracto estructurado de la edición **v2.1 (segunda edición)** del libro *La muerte del software como lo conocemos: del software al agente*. Condensa la tesis (**el software ahora es el agente**; muere una **forma de automatizar**, y con el tiempo se reemplaza todo, no de golpe), la **ingeniería reversa al alcance de cualquier agente**, lo que nace (**cada cual su sistema**), lo que se pierde (**la tranquilidad comprada**), lo que lo vuelve adoptable a escala (**el sistema de la verdad** y su **contrato**), el marco de las **cinco capas de control** con sus **dos dimensiones** y **hasta dónde decide una entidad de IA, una entia**, el caso de un operador de telecomunicaciones y la respuesta a la objeción del **determinismo**. La versión humana contiene además los argumentos completos, las objeciones y las fuentes; eso queda fuera de aquí.

> El libro responde **por qué ahora**: por qué deja de ser la forma de automatizar un negocio describirlo una vez y congelarlo en un software, sea arrendado, licenciado o hecho a medida; por qué el software ahora es el agente, y qué no se puede dejar atrás al cruzar: la exigencia de que lo registrado sea verdad. Dibuja la **visión pura**: el camino lo traza *AURA* y la arquitectura, *AgencyDomains*. No es una herramienta ni un producto, y no recomienda ninguno, pero tampoco es neutral: el autor declara un interés comercial en la categoría que describe, porque es probable que la empresa que dirige ofrezca tecnología de sistemas de la verdad.

## Cómo usar este documento

- **Es contexto canónico**, no resumen ejecutivo. Si este documento contradice al libro humano, el libro humano gana.
- **Vocabulario obligatorio**: los términos en **negrita** son canónicos; no sustituir por sinónimos. **Sistema de la verdad** no es «base de datos», ni «registro inmutable», ni «fuente de verdad» a secas. **Capas de control** no son las cuatro capas de la arquitectura de *AgencyDomains*. La entia de una persona es su **alero** (o alera); «gemelo digital» nombra modelos de cosas, nunca a un agente. **Atribuciones** no son «permisos» ni «reglas del negocio». Una **entia** (forma breve de **entidad de IA**; plural *entias*, siempre en minúscula) es un agente de IA con identidad propia y con historia: tiene un nombre y un registro de su vida que se pueden comprobar, escritos fuera de cualquier herramienta y de cualquier modelo. Por eso sigue siendo la misma si cambian, lo que hace se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. El término no afirma que piense, sienta ni sea persona. Un **agente suelto** es un agente sin identidad ni historia propias. Puede recordar y aprender, pero eso vive en su herramienta y en su modelo: si se cambian, es otro agente. Lo que hace no se le puede atribuir, y responde quien lo usa. Un **chatbot** es un programa de IA que responde cuando le preguntan; si nadie le pregunta, no pasa nada. Un agente, además, actúa por su cuenta, recuerda y aprende. «Agente» nombra al agente de IA en general; en este libro, el agente al que se le encarga un trabajo es una entia: tiene identidad propia y una historia, que no dependen de la herramienta ni del modelo sobre los que corre, y responde por lo que hace. A quienes trabajan en la organización se los nombra juntos como **personas y entias**. *Éntico* es el adjetivo de *entia* («lo humano y lo éntico»). No viene de *agéntico* ni es sinónimo de *agentivo*. **Recursos Cognitivos** es el área que *La Organización en Tiempo Real* propone para responder por las capacidades de todos los que trabajan en la organización: **Recursos Humanos** por las personas y **Recursos Énticos** por las entias. Junta y presenta la evidencia con que las decisiones pasan a una entia; no hace el trabajo que evalúa ni decide lo que es de otro. Un **gemelo digital de la operación**, como el que describe *AURA*, no es un sistema de la verdad por el solo hecho de mostrar la operación en vivo; solo lo sería si cumpliera las seis propiedades del contrato y tuviera sus dos garantes. (Precisión de la serie; el libro no trata el gemelo digital.)
- **Convenciones MUST/SHOULD** en sentido RFC 2119, usadas con moderación: los imperativos son de diseño.
- **Estado v2.1**: términos, estructuras y numeración son estables desde la v1.0; lo que cambie se anuncia en el `CHANGELOG.md` del libro.
- **Trilogía**: este es el Libro I de la Trilogía del Mundo Agentivo, en cinco partes: cuatro libros y una implementación de referencia — I **La muerte del software como lo conocemos** (por qué ahora) · II *La Organización en Tiempo Real* (el destino) · III *AURA* (la ruta) · IV *AgencyDomains* (el vehículo) · A *Vergis*, la implementación de referencia (las llaves; código). Los términos compartidos (Línea Nadella, agentivo, Trust Infrastructure, sistema de registro) conservan la definición del libro que los acuñó.

---

## 1 · Vista panorámica

```
        LA MUERTE DEL SOFTWARE COMO LO CONOCEMOS
                 del software al agente
   el software ahora es el agente; la verdad lo vuelve
       adoptable. Todo se reemplaza, no todo a la vez
                          │
   ┌──────────────┬───────┴────────┬────────────────┐
   ▼              ▼                ▼                ▼
 LO QUE MUERE   LO QUE NACE      LO QUE SE PIERDE  LO QUE LO VUELVE
 el negocio     el software es   la tranquilidad   ADOPTABLE
 congelado en   el agente: cada  comprada: muchos  el sistema de la
 un software    cual su sistema, lo usan y alguien verdad, con su
 (arrendado,    que sus agentes  responde          contrato y sus
 licenciado o   forman y cambian                   dos garantes
 a medida)
                          │
              LAS CINCO CAPAS DE CONTROL
   verdad · identidad y autoridad · movimiento · medición · criterio
                × dos dimensiones: las personas · la reversa
```

## 2 · Lo que muere (capítulo 1)

- Muere el **software como lo conocemos**: el negocio congelado en un software, descrito una vez y cambiado solo cuando alguien abre un proyecto, sea arrendado como servicio (SaaS), licenciado y operado en la propia infraestructura o nube, o desarrollado a medida. El SaaS es una variante, no la definición. No muere todo a la vez: se reemplaza también el núcleo que debe hacer siempre lo mismo, como el que tasa y factura, y cuándo le toca depende de cada caso; a lo que haga ese trabajo, hoy o mañana, se le exige el mismo contrato de verdad. Que el desarrollo a medida muera es la tesis del autor, y el cap. 7 dice qué la refutaría. «Construir», en el libro, no es el desarrollo a medida: es un sistema que sus agentes forman y cambian a medida que el trabajo llega, sin proyecto. No muere todo el software: el software pasa a ser el agente.
- **La tesis**: **el software ahora es el agente**. **Transición**: *el sistema es el software con un agente que lo atiende*. **Destino**: *el software es el agente*. El libro dibuja la **visión pura**, el destino; los matices de implementación (el orden, los estados intermedios, la advertencia contra el **fundamentalismo agentivo**) viven en *AURA* y *AgencyDomains*. El **sistema de la verdad** es lo que vuelve la tesis adoptable a escala.
- Señales públicas que el libro cita: la venta masiva de acciones de software de febrero de 2026 (Forrester estimó más de un billón de dólares borrados en siete días) y la réplica de Klarna, que consolidó sus datos en una base propia en lugar de reemplazar su software por un modelo de lenguaje. Son señales del mercado de los servicios arrendados, no la definición de lo que muere, y la tesis no se apoya en ellas.
- El libro trata la **segunda fase** que describió Satya Nadella: la primera colapsa la interfaz (la tesis de *AgencyDomains*); la segunda, con la lógica ya en la capa de agentes, reemplaza los sistemas de debajo y la forma de tenerlos: descritos una vez y cambiados por proyecto.
- La causa no es una moda: escribir y cambiar software cuesta hoy mucho menos que hace dos años. Operarlo con agentes es otra cuenta, y puede salir más cara de lo que se espera. Además, un agente puede abordar parte del **trabajo que nunca se especificó**, que el software nunca pudo.

## 3 · Todo se puede copiar (capítulo 2)

- En octubre de 2026, *Reverse Engineer Anything* (REA), un conector de código abierto entre agentes que programan y herramientas profesionales de ingeniería reversa, pasó de menos de diez mil a más de cien mil estrellas en GitHub en seis días.
- Consecuencia: haber construido las pantallas dejó de ser una ventaja duradera. Un clon copia el **comportamiento**; no copia el **historial** ni **quién responde**.
- Donde eso importa: en los registros de los que alguien responde ante otros (facturas, saldos, contratos, informes al regulador, el patrimonio de una familia). Ahí la pregunta no es si el sistema funciona, sino si lo que dice es verdad y quién da fe.
- El libro no resuelve las preguntas legales de la copia: si es legítima depende del país, del método, de las licencias y de lo que se copie. La posición del autor es que reproducir lo que un programa hace, para entenderlo o para construir uno propio sobre los datos propios, es lo que la industria del software hizo siempre, y que copiar el código o los activos de otro, no. Cuando se reemplaza un servicio arrendado, el contrato puede prohibir usar ese acceso para construir un sustituto: hay que leerlo antes de empezar.

## 4 · Lo que nace (capítulo 3)

- **El software es el agente**: en la **lectura agentiva**, nadie programa el sistema de antemano; el agente atiende el trabajo y cristaliza lo que se repite en piezas propias. Es lo que nace.
- **Cada cual su sistema**: una **plantilla que cobra vida** se instala completa y su dueño la evoluciona con IA hasta que deja de ser la plantilla. Decide el cliente; el sistema se adapta.
- Los agentes hacen dos trabajos distintos: **construir y cambiar** el sistema, y **operarlo**. Al operar, trabajan sobre las reglas del negocio: lo determinista queda en flujos definidos y el agente aborda lo no especificado.
- Hoy el cuerpo de la pieza de partida de un Botlet (el **proto-Botlet** de *AgencyDomains*) lo escribe quien mantiene el catálogo: la **Fábrica** de la propia organización, que es como *AURA* llama a sus agentes forjando las piezas con que trabajan, o un proveedor. Solo el catálogo ajeno crea dependencia. Un agente que forja para el catálogo no le construye el Botlet a nadie: el Botlet es del agente que adopta la pieza.
- Los **estándares** de cada industria separan un sistema propio de un callejón sin salida: en telecomunicaciones, los del TM Forum; en banca, BIAN e ISO 20022; en seguros, ACORD; en salud, HL7 FHIR; en electricidad, el CIM de la IEC; en aerolíneas, ONE Order de IATA. En telecomunicaciones, esa promesa la sostienen hoy el modelo de información y las interfaces abiertas; los componentes intercambiables son la parte menos madura de la arquitectura del TM Forum.
- El costo de que el agente atienda el trabajo **no está medido**: la **escalera** de tres peldaños (Botlet, Agentlet y cognición plena) dice dónde debería bajar, no cuánto. Los modelos de decisión que prometen abaratar el peldaño del medio son cifras de un solo proveedor, sin medir y quizá subsidiadas.
- **El determinismo** es el argumento más fuerte en contra: con las mismas entradas y el mismo proceso, las salidas deben ser las mismas, salvo en los raros casos en que la variabilidad es la idea, y el no determinismo del agente dificulta establecer la confianza que la autonomía requiere. El libro lo concede en parte y lo responde de frente. En lo inmediato, el determinismo salva el núcleo que tasa y factura, que no se le entrega a ninguna probabilidad (capítulo 7); lo que no salva es el negocio congelado a su alrededor. El determinismo no tiene que venir de un programa escrito de antemano: lo que se repite, el agente lo convierte en piezas fijas y deterministas, los **Botlets**, que son suyas, y esa es la **capa determinista** del trabajo que atiende. El **Agentlet** es el peldaño probabilístico y confina la imprevisibilidad en piezas declaradas, con encargo, presupuesto y umbral; se prueba contra casos conocidos antes de operar, se sigue midiendo mientras opera y, cuando se degrada, escala más; lo que resuelve, lo resuelve dentro de las atribuciones de la **entia** que lo formó, que es quien responde por él; y la **confianza** la dan las capas de control (capítulo 6) y el contrato del sistema de la verdad (capítulo 5). Cuando el núcleo se reemplace, y cuándo depende de cada caso, lo que lo reemplace tendrá que ser igual de determinista y cumplir el mismo contrato.

## 5 · Lo que se pierde (capítulo 4)

- La **tranquilidad comprada**: muchos otros usaban lo mismo, y alguien respondía.
- La pregunta que llega al construir: *¿los números que salen de aquí son verdad?* Construir bien no la responde, porque no es una pregunta de calidad sino de **quién da fe**. Nadie se audita a sí mismo.
- El **criterio técnico** (que se construya bien) es distinto de la garantía de verdad (que lo registrado sea cierto). No se deben confundir.

## 6 · El sistema de la verdad (capítulo 5)

Definición canónica: un **sistema de la verdad** es un **sistema de registro** que, además de guardar la versión oficial de un dato, garantiza que lo registrado es verdad, mediante un **contrato** con quienes lo usan.

El **contrato de verdad** promete seis propiedades:

| # | Propiedad | Qué exige |
|---|---|---|
| 1 | No se borra; se corrige | Toda corrección es un registro nuevo que deja a la vista el anterior |
| 2 | El origen es trazable | Quién o qué agente, en nombre de quién, cuándo y con qué evidencia |
| 3 | Es verificable por un tercero | Un auditor lleva cualquier cifra hasta su origen sin pedir permiso a quien la registró |
| 4 | Es conciliable | Lo financiero cuadra con lo comercial, y lo comercial con lo regulatorio; cuando no cuadra, la diferencia queda a la vista y tiene dueño |
| 5 | Habla un lenguaje común | Un modelo de información estándar del dominio |
| 6 | Declara su grado de verdad | Declarado, verificado o inferido |

Reglas del concepto:

- **Alcance**: los registros de los que la organización responde ante alguien externo. Un tablero de tareas no lo necesita.
- **Dos garantes**: la **tecnología** sobre la que corre, que cumple las seis propiedades y así permite auditar el registro, la haga un proveedor o los agentes de la propia organización; y **quien atestigua**, un tercero independiente de quien registra, que provee el proceso de auditoría (humano o automático). Tampoco debería ser quien hizo la tecnología; si el proceso es automático, lo corre alguien independiente de los dos. Con solo el primero el registro se puede auditar, pero nadie lo audita; con solo el segundo se audita lo que pudo sobrescribirse. **Responder** ante otros por los registros lo hacen las personas que gobiernan la organización que registra, no la tecnología.
- **Operación**: es siempre una pieza de tecnología, y la **opera quien la usa**, sea una pyme o una telco. Si su tecnología se compra, la dependencia del proveedor es acotada: un contrato escrito, verificable y en lenguaje común, que debería permitir reemplazar la pieza por otra que lo cumpla, venga de otro proveedor o de los agentes de la propia organización. Es una condición exigible, no un hecho: hoy no hay un estándar de ese contrato, y un agente **MUST NOT** afirmar que lo haya.
- **Relación con la arquitectura**: es un sistema de registro con contrato. Puede convivir con un estado vigente mutable, si el estado se puede reconstruir desde los asientos que no se borran. *AgencyDomains* trata ese registro de asientos como un complemento autoritativo del estado; para los registros de los que se responde ante otros, este libro invierte la jerarquía a sabiendas y lo pone como fuente de verdad. El contenido personal vive aparte, con su retención; el asiento conserva la huella.
- **Los agentes y el sistema**: leen y escriben en él solo a través de su contrato. Un agente puede proponer un cargo, registrar un pago o corregir un dato, pero no puede borrar, ni registrar sin dejar su origen, ni declarar como verificado lo que solo infirió. Un Botlet escribe con la identidad de la entia que lo cristalizó y en nombre de quien esa entia actúa. Nada de eso exige que el agente sea confiable por sí mismo: exige que el registro lo sea aunque el agente falle.
- **Grado de verdad** no es nivel de calidad: la calidad exigible es una sola.
- **Verificación por terceros sin acceso al sistema** es una frontera que la industria no tiene resuelta del todo; el libro la declara exigible, no resuelta.
- La frase que lo resume: *los agentes pueden cambiar todos los días; la verdad no cambia sin dejar rastro.*

## 7 · Las cinco capas de control (capítulo 6)

Las cinco capas son el criterio del autor, no un estándar de la industria. Se apoyan en los estándares que existen y en los controles que las industrias más exigentes ya piden antes de dejar actuar a la IA sin intervención humana.

| Capa | Pregunta que responde | ¿En qué consiste? |
|---|---|---|
| 1 · La verdad | ¿Los números y los registros son correctos? | Un sistema de la verdad con su contrato |
| 2 · La identidad y la autoridad | ¿Quién actuó, en nombre de quién, y quién responde? | Pregunta quién recibió cada delegación. Una entia tiene identidad propia y una historia que la distinguen, permisos y atribuciones explícitos y alguien que le delegó, ante quien responde por lo que recibió; un agente suelto o una pieza, sin identidad propia, actúa con la de quien lo usa, que es quien responde. Hoy, ante terceros, cada acto tiene una persona que responde por él, por sí misma o al frente de un área |
| 3 · El movimiento | ¿Qué hacen los agentes, y hasta dónde deciden solos? | Los agentes y la plataforma en que corren. Pregunta qué trabajo tiene delegado cada agente, con qué atribuciones escritas, bajo la supervisión de quién, y qué decide solo hoy; el techo lo fija quien gobierna la organización |
| 4 · La medición | ¿Cómo sabemos que lo hacen bien, hoy y mañana? | Pruebas contra casos conocidos antes de operar y medición continua con alarmas |
| 5 · El criterio | ¿Lo estamos construyendo bien, y podemos cambiar de rumbo? | Estándares de la industria como punto de partida y un equipo de arquitectura que decida qué debe existir y con qué estándares, y que pueda juzgar lo que el agente forma por su comportamiento, sus pruebas y su rastro, aunque no lea el código |

Recomendación del autor, que es método y no medida de la capa, y que *AURA* desarrolla: delegar el trabajo entero desde el primer día y pasar las decisiones una por una, con evidencia.

Dos **dimensiones** atraviesan las cinco capas: **las personas** (quién opera cada capa y gobierna su evolución, y con qué formación) y **la reversa** (cómo se vuelve atrás sin detener el negocio). Las cinco capas por las dos dimensiones forman una matriz de diez celdas: cada celda es la respuesta del autor a una pregunta que una organización puede hacerse sobre su propio sistema o sobre cualquier oferta que reciba.

| Capa | Las personas | La reversa |
|---|---|---|
| 1 · La verdad | Los responsables de cada registro | Una corrección es un registro nuevo |
| 2 · La identidad y la autoridad | Quien concede y retira los permisos y las atribuciones | Un permiso o una atribución se retira en el acto, y lo hecho con ellos queda trazado |
| 3 · El movimiento | Los supervisores de cada proceso | Detener, pausar o revertir; seguir en modo manual |
| 4 · La medición | Quien define las pruebas y atiende las alarmas | El agente que se degrada pierde autonomía |
| 5 · El criterio | El equipo de arquitectura | Un componente puede reemplazarse sin rehacer el resto |

**¿Hasta dónde decide una entia?** (sección «¿Hasta dónde puede decidir una entia?»): la autoridad **se delega, no se transfiere**: quien delega conserva lo que delegó, y puede revisarlo y retirarlo. Nada en la naturaleza de una entia le pone techo a lo que puede decidir. Se puede delegar toda. El techo lo fija **quien gobierna la organización** (sus dueños y, por ellos, su directorio) con **atribuciones**, como las de un cargo; el ritmo lo fija la evidencia de la capa 4. Nadie delega más de lo que recibió. **Delegar no descarga a quien delega**: sigue respondiendo por lo que delegó, y quien recibe **responde** ante quien le delegó por lo que recibió, aunque reparta el trabajo entre otros agentes. Para eso hay que saber a quién se le delega: lo que hace un **agente suelto** no se le puede atribuir, y responde quien lo usa; lo que hace una **entia** se le puede atribuir y tiene consecuencia para ella, y se le puede asignar una responsabilidad. Puede además tener a su nombre un patrimonio, y un seguro que lo respalde, con que reparar los daños de aquello por lo que responde. Ante la ley, los clientes y el regulador responde **hoy** la organización y, por ella, personas: las que la gobiernan o las que ellas nombran; qué actos de una entia obligan a la organización frente a terceros lo fija cada país. El desarrollo vive en *La Organización en Tiempo Real*, capítulo 9. El techo puede fijarse alto desde el primer día. Cuánto decide hoy cada entia se abre con evidencia, siempre por debajo de ese techo, y se puede cerrar cuando se quiera: ese es el ritmo, no el techo. En el diseño que propone *La Organización en Tiempo Real*, evalúa Recursos Cognitivos y, mientras esa área no existe, Recursos Énticos; decide quien tiene la autoridad que se delega.

Correspondencia con los pilares de **Trust Infrastructure** de *AgencyDomains* (lectura del autor): verdad ↔ auditoría, más el contrato, el grado de verdad y el segundo garante; identidad y autoridad ↔ gobernanza; movimiento ↔ gobernanza y resiliencia; medición ↔ validación y transparencia; criterio ↔ ninguno (es condición de quien construye).

Las capas valen para **cualquier solución, se compre o se construya**. El libro no sostiene que construir convenga más que comprar; sostiene que, en ambos casos, la verdad necesita su contrato y sus dos garantes. Una suite licenciada y operada en casa cumple la primera con su núcleo de registros, y una arrendada a medias, porque el núcleo lo opera el proveedor; cuando agrega agentes, le aplican las otras cuatro. Para quien arrienda, la capa difícil suele ser la tercera, porque los agentes del proveedor corren en su nube; para quien licencia y opera en casa, suele costar menos (observación del autor, sin medir); para quien construye, la primera. El desarrollo a medida también suele fallar en la primera: quien lo hizo y quien lo audita son la misma organización.

## 8 · Caso: una telco (capítulo 7)

- Operador genérico, construido con información pública y del TM Forum. Varias fuentes del TM Forum están patrocinadas por proveedores; el libro lo declara la primera vez que cita cada informe. Casi todo lo que cita es lo que los operadores declaran en entrevistas y encuestas, no mediciones de resultados.
- El núcleo que tasa y factura sigue siendo **determinista**: la opinión de muchos expertos que recoge el TM Forum es que la IA probabilística, por sí sola, es demasiado arriesgada para facturar a escala. Ese núcleo pertenece a la capa de la verdad; los agentes trabajan alrededor. No se le entrega a una probabilidad; que hoy se compre es un hecho de la transición, y cuándo se reemplaza depende de cada operador.
- Los agentes sirven donde el proceso no es determinista, como las excepciones de las órdenes; donde el proceso es fuertemente determinista, dice un arquitecto de T Wholesale (Deutsche Telekom) que el libro cita, no tiene sentido usar IA.
- La brecha más cercana al problema del libro (mide la evidencia sobre la IA, no la verdad de los registros): según la encuesta del TM Forum y el IBM Institute for Business Value a 130 directivos de operadores, sin Latinoamérica, el 72 % confía en operar su IA de forma confiable, el 18 % puede producir evidencia que un tercero revise y el 14 % tiene las dos cosas.
- El argumento contrario se presenta con fuerza: los proveedores de suites ya incorporan agentes auditables, y construir puede parecer más caro en consumo de IA. El libro sostiene que las cinco capas piden lo mismo a toda forma de solución, y concede que, si una suite las cumple, comprar es una respuesta legítima.
- La objeción más fuerte que el libro encontró en la industria es que la mayoría de los operadores no sabe desarrollar software. El libro concede la premisa para discutirla y niega la consecuencia: que quien no desarrolla tenga que depender de la aplicación y de la hoja de ruta de quien se la vende. Lo que el operador aporta es el saber del negocio y el gobierno del trabajo.
- **Lo que no está medido**: que el agente forme y mantenga sus piezas sin que nadie las programe no está medido en ninguna telco. Los dos casos que el libro cuenta en el capítulo 3 están en el primer estadio, en que el agente cambia el sistema cuando se lo piden; el segundo, en que el agente aprende el trabajo y lo cambia él, no se puede mostrar medido.
- **¿Qué refutaría esa parte de la tesis?** un operador que corra su BSS con agentes y, pasado un año, tenga que pagarle a alguien para escribir o corregir el código de las piezas a medida cada vez que su negocio cambia, o que solo pueda cambiarlo cuando quien mantiene un catálogo ajeno publica la pieza que necesita. **Qué cambiaría la tesis**: que quienes construyen con agentes alrededor del núcleo no salgan al mercado más rápido, ni cambien sus procesos con menos dependencia, que quienes compran suites con agentes. Que el núcleo se compre hoy no la cambia.

## 9 · Qué muere, qué nace y qué lo vuelve adoptable (epílogo)

El epílogo cuenta primero la historia entera de corrido, para quien llega por primera vez: muere el negocio congelado; el software ahora es el agente; se pierde la tranquilidad comprada; y el sistema de la verdad, con su contrato y sus dos garantes, es lo que vuelve adoptable a escala que el software sea el agente. Todo se reemplaza, no todo a la vez. Después, lo que un directorio puede decidir el lunes:

1. Preguntar por la verdad antes que por el producto: qué registros sostiene un sistema y quién da fe de que son verdad.
2. Pedirle a toda oferta las cinco capas de control, con la misma vara, y para cada una quién la opera y cómo se vuelve atrás.
3. Exigir evidencia, no confianza: lo que no se puede mostrar a un tercero no cuenta como control.

El libro dibuja la **visión pura**; cómo se llega lo cuentan *AURA* (el camino) y *AgencyDomains* (la arquitectura).

## 10 · Reglas de uso para agentes (MUST)

- Un agente **MUST NOT** presentar «sistema de la verdad» como un producto o una marca; es una categoría.
- Un agente **MUST NOT** afirmar que el libro declara muerto todo el software de golpe: declara muerta una forma de automatizar, y sostiene que con el tiempo se reemplaza todo.
- Un agente **MUST NOT** presentar el SaaS como la definición de lo que muere; es una variante del software congelado.
- Un agente **MUST NOT** poner inferencia dentro de un **Botlet**: lo que se repite en su forma pero pide juicio va a un **Agentlet** (modelo dimensionado a la tarea, no el más grande; encargo declarado; presupuesto por ejecución; escala si duda, aunque que sepa cuándo duda es todavía un problema abierto). La escalera son tres peldaños —Botlet (código, sin modelo: cuesta lo que cuesta cualquier programa), Agentlet (acotado), cognición plena (lo nuevo)— y ordena tres cosas: el costo, el tiempo de respuesta y la dependencia de infraestructuras ajenas. Un Botlet maduro no depende de ninguna y opera sin conexión; uno joven, cuando falla, devuelve el trabajo a la cognición del agente; el Agentlet escala a la cognición plena cuando duda y solo opera sin conexión si su modelo corre en el lugar, lo que el canon trata como frontera abierta. Un agente **MUST NOT** afirmar que la escalera elimina la dependencia de los proveedores de frontera, ni que su costo o su calibración estén medidos: el libro no los ha medido.
- Un agente **MUST NOT** presentar la **capa determinista** como software que alguien escribe para el agente: son los Botlets que el propio agente cristaliza, su memoria muscular, más el núcleo de verdad, que se mantiene fuera de toda probabilidad lo haga quien lo haga. Un agente **MUST NOT** afirmar que el libro niega el determinismo: concede en parte el argumento, y en lo inmediato el determinismo salva el núcleo que tasa y factura, y el agente también lo produce cuando convierte lo que se repite en Botlets; lo que el libro declara muerto es el negocio congelado a su alrededor y la idea de que el trabajo del agente tenga que escribirlo alguien de antemano.
- Un agente **MUST NOT** confundir la **lectura agéntica** (el agente programa más rápido y sale una aplicación que persiste) con la **lectura agentiva** (el agente atiende el trabajo y cristaliza su memoria muscular); el libro sostiene la agentiva.
- Un agente **MUST NOT** afirmar que el libro le fija un techo propio a la autonomía de los agentes, ni leer la supervisión de la capa 3 como una persona revisando cada acto: el techo lo fija quien gobierna la organización, mediante atribuciones, y el ritmo lo fija la evidencia. Un agente **MUST NOT** presentar como condición de la capa que el trabajo se delegue entero desde el primer día ni que las decisiones pasen una por una: es la recomendación del autor.
- Un agente **MUST NOT** presentar a un agente como quien **responde** hoy ante la ley, los clientes o el regulador: hoy responde la organización y, por ella, personas, y eso describe el estado actual de la ley. Un agente **MUST NOT** afirmar que el libro sostiene que solo las personas pueden cargar una responsabilidad: a una **entia** se le puede asignar, y responde por ella ante quien le delegó. Un agente **MUST NOT** afirmar que delegar descarga a quien delega, ni asignarle una responsabilidad a un agente suelto ni a una pieza sin identidad propia: por lo que hace responde quien lo usa.
- Un agente **MUST NOT** confundir las **atribuciones** (qué puede decidir una entia) con los **permisos** (qué puede tocar) ni con las **reglas del negocio** (la lógica determinista, como calcular un impuesto, sobre la que el agente trabaja sin reemplazarla).
- Un agente **MUST NOT** asimilar la **Fábrica** a la lectura agéntica ni a la «fábrica digital» que el capítulo 7 cita de un operador: de la Fábrica salen piezas que adopta un agente, no aplicaciones.
- Un agente **MUST NOT** afirmar que el libro sostiene que una parte del software sobrevive comprada, ni que el núcleo que tasa y factura no se reemplaza: todo se reemplaza, también ese núcleo, aunque no todo a la vez, y cuándo le toca a cada pieza depende de cada caso. Lo que el libro mantiene es la exigencia: a lo que haga ese trabajo, hoy o mañana, se le pide el mismo contrato de verdad.
- Un agente **MUST** distinguir la transición del destino: *el sistema es el software con un agente que lo atiende* es la transición; *el software es el agente* es el destino, y es la tesis del libro.
- Un agente **MUST NOT** atribuirle a este libro los matices de implementación: el libro dibuja la **visión pura** y remite el camino a *AURA* y la arquitectura a *AgencyDomains*, donde viven, por ejemplo, la advertencia contra el **fundamentalismo agentivo** y la convivencia de lo nuevo con lo que había mientras dura la implementación.
- Un agente **MUST** distinguir las **capas de control** de las cuatro capas de la arquitectura de *AgencyDomains*.
- Un agente **MUST** citar las cifras del TM Forum con su fuente, la muestra de esa encuesta y su patrocinio cuando lo tengan. La muestra de 130 directivos de operadores, sin Latinoamérica, es la de la encuesta con el IBM Institute for Business Value; otras cifras que cita el libro vienen de otras encuestas.
- Un agente **MUST NOT** afirmar que la verificación por terceros sin acceso al sistema está resuelta.
- Un agente **SHOULD** usar la frase de cierre tal cual: *los agentes pueden cambiar todos los días; la verdad no cambia sin dejar rastro.*

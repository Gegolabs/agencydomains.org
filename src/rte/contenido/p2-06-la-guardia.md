# 6. La guardia

*En la película: las 15:00. Andrés estaba en una subestación sin señal, exactamente donde debía estar, y su agente respondió por él — con sus condiciones, y con un límite: "es un compromiso que él hizo y no delegaría su palabra". Este capítulo explica qué madurez hace posible esa escena, y quién responde por ella. Es la cuarta cara: el agente que monta la guardia — y da la cara — para que tú puedas estar en un solo lugar.*

## Dos interfaces de un mismo agente

La conversación de la industria sobre el agente que representa a una persona imagina, por lo general, dos sistemas: el asistente personal que te sirve, y un doble que te representa — el segundo como un proyecto futuro, separado, a construir "cuando la tecnología madure". La tesis de este capítulo es que esa imagen está equivocada en lo esencial: **son el mismo actor con dos interfaces**. Este libro lo llama el **alero** de la persona — o la alera, según el agente —: el compañero de ala, el *wingman* de la aviación, que vuela junto a quien lidera la formación y cubre lo que ese piloto no alcanza a ver. No es un nombre propio. Nombra un oficio: el de trabajar al lado de alguien, recibir lo que esa persona le delega y, con el tiempo, dar la cara por ella.

La **interfaz interna** mira hacia el usuario: media entre él y los sistemas, administra su atención, ejecuta sus intenciones — todo lo descrito en los capítulos 2 a 5. La **interfaz externa** mira hacia los demás: responde consultas en nombre del usuario, sostiene sus criterios, decide lo que él delegó.

No hay dos construcciones, hay **una maduración**. Un alero que lleva meses mediando la comunicación de su persona — observando cómo prioriza, qué condiciones pone, qué delega y qué jamás — ya es un representante en estado embrionario. La pregunta de diseño no es "¿construimos el doble?" sino **"¿cuándo sabe lo suficiente como para dar la cara?"**. Y la transición no es un proyecto: es una habilitación — el mismo agente, el mismo contexto acumulado, una nueva interfaz expuesta.

La consecuencia gerencial de esta tesis es inmediata: la representación no se compra, **se cultiva**. Cada mes de operación en modo agentivo entrena la futura capacidad de representación. La organización que pospone la segunda liberación pospone, sin saberlo, la tercera.

## El espectro de madurez

Ningún agente nace representando. La capacidad progresa por un espectro de cuatro estadios, y lo que separa cada uno del siguiente no es tecnología — es contexto acumulado y confianza otorgada:

| Estadio | ¿Qué hace el agente? | ¿Quién actúa? |
|---|---|---|
| **Asistente** | Ayuda dentro de la tarea: redacta, resume, busca | La persona, en cada interacción |
| **Mediador** | Asume la logística comunicacional y de coordinación completa (capítulos 2–5) | La persona decide; el agente transporta |
| **Representante en consulta** | Responde por su usuario ante otros: informa posiciones, verifica condiciones, anticipa criterios | El agente informa; la palabra final es de la persona |
| **Representante con delegación** | Decide y ejecuta dentro de sus atribuciones: aprueba lo menor, agenda lo rutinario, responde lo frecuente | El alero, dentro de sus atribuciones; la persona revisa y puede revertir |

Las tareas se le delegan al alero desde el primer día: para eso está. Lo que recorre el espectro es la palabra — hablar por su persona ante otros —, y ese orden es innegociable: nadie delega su firma en un alero que no ha demostrado, durante meses de mediación, que entiende cómo piensa su persona. El último estadio no tiene techo propio: llega hasta donde lleguen las atribuciones que su persona le fije, dentro de las que ella misma recibió.

<!-- FIG:f04-espectro-representacion -->
![El espectro de madurez de la representación](figuras/f04-espectro-representacion.png)

La escena de las 15:00 fija el estadio tercero sin necesidad de teoría: el alero de Andrés respondió con la holgura verificada y las condiciones que su usuario pondría — y marcó una como no delegable, porque involucraba la palabra empeñada de Andrés, ofreciendo dejar el cambio pre-aprobado para su ratificación. Esa frase — *esto no me toca decidirlo a mí* — es la marca del representante maduro: sabe, sobre todo, lo que no le corresponde.

## Las preguntas incómodas

**¿Puede un agente representar fielmente a una persona?** No perfectamente — y la pregunta está mal calibrada. Un asistente ejecutivo humano tampoco representa perfectamente a su jefe, y las organizaciones funcionaron sobre esa imperfección durante un siglo. La utilidad de la representación no exige perfección: exige acertar en lo delegado y **escalar lo que lo excede**. El diseño correcto no persigue el cien por ciento de fidelidad sino el cien por ciento de honestidad sobre los límites.

**¿Quién responde cuando el agente se equivoca?** El que delegó — exactamente como cuando se delega en un subalterno. Si el alero aprueba un gasto menor dentro de las atribuciones que recibió y resulta un error, responde quien se las fijó, y el alero responde ante esa persona. El caso difícil es el restante: el agente que actúa *fuera* de sus atribuciones, por falla o por interpretación. Ahí quien delegó sigue respondiendo, y por eso la delegación exige atribuciones fijadas de antemano: límites explícitos, trazabilidad completa de cada actuación en nombre de otro, y la regla por defecto de que ante la ambigüedad se escala. **La delegación sin atribuciones no es madurez — es negligencia con interfaz amable.** La instrumentación de esas atribuciones — permisos por ámbito, datos sensibles protegidos, registro auditable de cada actuación — es la infraestructura de confianza que *AgencyDomains* especifica; aquí basta saber que existe, y que sin ella no hay delegación seria.

**¿Qué sabe mi agente de mí — y quién decide el perímetro?** La representación se alimenta del contexto acumulado, y eso vuelve urgente una frontera que el paradigma anterior nunca necesitó nombrar: la **privacidad frente al propio agente**. La regla de este mundo es que el perímetro lo decide la persona, no el sistema, y se declara en el momento: lo que se marca *fuera de registro* no entra al modelo que el agente tiene de ti — verificablemente — y por tanto tampoco a lo que tu representante sabe, dice o usa en tu nombre. La escena de los zapatos es el caso doméstico de un principio serio: un representante fiel no es el que lo sabe todo de ti — es el que sabe exactamente lo que tú decidiste que supiera.

**¿Y la disponibilidad no era una virtud?** La oficina del canal confunde disponibilidad con compromiso: quien contesta a las once de la noche "está puesto". Esta cara propone la medida inversa de salud organizacional: que la gente pueda estar **en un solo lugar a la vez** — en campo, en la decisión importante, en su casa — sin que la organización se detenga ni se lo cobre. La representación no reemplaza a las personas: les devuelve el derecho a no ser ubicuas. Y la medida de la cara es doméstica y exacta: **la hora en que tu día termina de verdad**. En la película fueron las 17:00 — lo pendiente quedó en manos de alguien que no se cansa, porque el que ahora monta la guardia es el sistema.

Con la guardia, el cuadro de las cuatro caras está completo. Falta lo que las vuelve alcanzables — la puerta por la que una organización real entra a este mundo — y ese es el capítulo siguiente.

> **Lo esencial**
>
> - El asistente que te sirve y el doble que te representa no son dos sistemas: son dos interfaces de un mismo agente que madura — tu **alero**.
> - Las tareas se delegan desde el primer día; la palabra recorre un espectro de cuatro estadios — asistente, mediador, representante en consulta, representante con delegación — y ese orden no se salta.
> - La representación se cultiva con meses de mediación; posponer la segunda liberación pospone la tercera.
> - La delegación exige atribuciones: límites explícitos, trazabilidad, escalamiento ante la duda. Quien delega sigue respondiendo, y el alero responde ante quien le delegó.
> - El perímetro de lo que el agente sabe de ti lo decides tú, y se declara: lo "fuera de registro" no entra a tu modelo ni a tu representación.

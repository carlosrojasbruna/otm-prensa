# Guía docente · ¿Evacuar toda la ciudad o esperar un día más?

Tarea `2026-12-evacuar-alberdi-o-esperar` · guía versión 1 · 2026-12-29. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Evacuar toda la ciudad o esperar un día más? |
| Noticia | Radio Cooperativa, «Muertos por inundaciones en Paraguay ya suman al menos 30», 2026-12-28, https://www.cooperativa.cl/noticias/mundo/paraguay/muertos-por-inundaciones-en-paraguay-ya-suman-al-menos-30/2026-12-28/162826.html |
| Nivel principal | U |
| Variantes | S |
| Contenidos | probabilidad y distribución normal; esperanza y decisión bajo incertidumbre; modelos dinámicos discretos; sensibilidad de parámetros |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 23/24 |
| Versión y fecha | v1 · 2026-12-29 |
| Cambios | rev. de la guía: correcciones de la revisión humana 2 (Carlos Rojas Bruna): evacuación voluntaria, nota de cuidado, condición para esperar, uso de R5, E1 y E2. |

## 1. Meta de la clase (C1)

Cómo los grupos convierten una decisión de evacuación en Alberdi en un problema con incertidumbre: qué deciden que es incierto (el nivel máximo del río), qué evento llaman crítico, qué supuestos fijan y cómo justifican evacuar todo, evacuar la zona baja o esperar. También se observa si distinguen los 10,55 metros de Alberdi de la situación de otras estaciones y si defienden una regla con sus condiciones, no un número único.

**Contenido.** Probabilidad y distribución normal, esperanza y decisión bajo incertidumbre, modelos dinámicos discretos y sensibilidad de parámetros.

**Subcompetencias de modelación.**

- Comprender la situación como decisión con costos y riesgos (P1-MRS)
- Simplificar: elegir la variable incierta, la cota crítica, el horizonte y la división por zonas (P2-RM)
- Matematizar el nivel del río y el costo esperado de cada decisión (P3-MM)
- Trabajar el modelo: probabilidad de superar la cota, umbral y sensibilidad (P4-WM)
- Interpretar el resultado como recomendación con condiciones (P5-INT)
- Validar con la información posterior y reconocer límites del modelo (P6-VAL)
- Comunicar a la autoridad una regla simple con sus supuestos visibles (P7-EXP)

**Meta social.** Trabajo cooperativo en grupos pequeños: explicitar y discutir supuestos antes de calcular, y defender ante otros grupos una recomendación que admite alternativas razonables.

**Evidencia que se recoge.**

- Reformulación escrita del problema como decisión y lista de datos que faltan (P1-MRS)
- Hoja de supuestos: cota crítica, fracción en zona baja, horizonte, costos relativos, y registro de las tarjetas solicitadas (P2-RM)
- Expresiones de costo esperado, umbral o árbol de decisión con probabilidades y pérdidas simbólicas (P3-MM)
- Cálculos o simulación y tabla de sensibilidad del umbral frente a deriva, dispersión y cociente de costos (P4-WM)
- Recomendación redactada con las condiciones en que cambia y los valores de parámetros que la sostienen (P5-INT)
- Comparación entre la predicción y lo ocurrido según la tarjeta R5, con lista de límites (P6-VAL)
- Informe o exposición con regla de decisión, gráfico del umbral y advertencias (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Umbral de probabilidad por pérdida esperada | U | Variable aleatoria normal para el nivel máximo; evacuar si p·L>c; umbral p*=c/L con análisis de sensibilidad. |
| R2 | Árbol de decisión con espera | U | Árbol de dos etapas (hoy o mañana) con probabilidades condicionales y valor esperado de la información. |
| R3 | Simulación de caminata aleatoria con deriva | U | Modelo dinámico discreto h(t+1)=h(t)+mu+sigma·epsilon(t), simulado muchas veces para estimar p y el costo esperado de cada política. |
| R4 | Margen de seguridad con proyección lineal | S2 | Proyección lineal del nivel con la tasa media de subida reciente y comparación con la cota crítica más un margen. |
| R5 | Comparación de escenarios sin probabilidad | S1 | Dos escenarios (llega o no llega a la zona baja) con costos de cada decisión y regla del peor caso. |

### Modelo inadecuado (RX)

Comparar directamente los 10,55 metros de Alberdi con el nivel récord de Asunción y concluir que Alberdi está en peor situación. Falla porque las lecturas de estaciones distintas tienen ceros de referencia diferentes y no miden la misma altura sobre el terreno; lo que importa es la distancia entre el nivel y la cota crítica local, no el valor absoluto.

### Solución de referencia

1) Definir el evento A: el nivel máximo del río en el horizonte T supera la cota crítica hc de las zonas pobladas. 2) Modelar el nivel como h(T)=10,55+mu·T+sigma·raíz(T)·Z con Z normal estándar (o como caminata aleatoria con deriva simulada); probabilidad p=1−Φ((hc−10,55−mu·T)/(sigma·raíz(T))). 3) Sea N=7.536 la población, f la fracción en zona baja, c el costo por persona evacuada y L la pérdida esperada por persona no evacuada si ocurre A. Evacuar a todos cuesta N·c. No evacuar a nadie cuesta p·f·N·L. Evacuar solo la zona baja cuesta f·N·c más el costo del aislamiento de las zonas altas. 4) Regla de umbral: evacuar la zona baja si p>c/L. 5) Opción de esperar un día: comparar el costo de decidir hoy con el costo esperado de decidir mañana con información actualizada (valor de la información), considerando que la ventana de evacuación puede cerrarse. 6) Sensibilidad del umbral frente a mu, sigma, hc y c/L. 7) Recomendar con condiciones y contrastar con el resultado posterior. Resultado: No hay un número único: la respuesta es una regla de decisión por umbral. Por ejemplo, si evacuar cuesta una veintena de veces menos que la pérdida evitada (c/L = 0,05), conviene evacuar la zona baja cuando p supere 0,05; evacuar a toda la ciudad solo se justifica si el aislamiento de la zona alta tiene un costo comparable. Con una deriva positiva sostenida y una cota crítica cercana al nivel actual, p resulta alta y la evacuación preventiva se justifica; si la deriva es nula o negativa, puede convenir esperar, si la cota crítica está lejos y la ventana de evacuación sigue abierta.

**Rango aceptable.** Umbral p* razonable entre 0,02 y 0,30 según el cociente costo/pérdida. Son defendibles: evacuar todo, evacuar la zona baja y esperar con monitoreo, siempre que se justifique con los supuestos y se muestre su sensibilidad.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Leer el problema como una pregunta de sí o no sobre toda la ciudad, sin ver que también cabe evacuar una parte o esperar. Algunos grupos pueden comparar los 10,55 metros de Alberdi con el récord de Asunción y concluir que Alberdi está peor; las lecturas de estaciones distintas no tienen el mismo cero de referencia, y lo que importa es la distancia a la cota crítica local. Con los datos de entrada falta la cota crítica, y cuesta notar que falta (bloqueo B12 al simplificar). |
| P2-RM | Los grupos no saben qué es incierto ni cómo acotarlo. Les cuesta fijar un evento crítico, la cota a partir de la cual se inundan las zonas pobladas, un horizonte de tiempo y una fracción de población en zona baja sin disponer de datos exactos. Pueden pedir las tarjetas sin saber para qué, o bloquearse esperando un dato que nadie tiene. El paso a una formulación matemática (B23) se traba si los supuestos quedan implícitos. |
| P3-MM | Pasar de supuestos verbales a una variable aleatoria o caminata con deriva y a una función de costo esperado de cada decisión. Costos y pérdidas no vienen en cifras, así que hay que trabajarlos de forma simbólica o relativa. Además, el costo de una vida y el de una evacuación innecesaria son difíciles de comparar y pueden llevar a evitar el modelo (B34). |
| P4-WM | Calcular la probabilidad de superar la cota exige fijar deriva y dispersión de las subidas diarias, y ningún dato las entrega. Pueden aparecer errores al estandarizar la normal o al interpretar la simulación. También cuesta explorar parámetros de forma ordenada en vez de probar un solo valor (B45). |
| P5-INT | Traducir un umbral o un costo esperado a una recomendación concreta. Los grupos tienden a dar una respuesta única sin decir bajo qué condiciones cambiaría, o a dejar el resultado como número sin decir qué haría la autoridad (B56). Esperar un día exige considerar que la ventana de evacuación puede cerrarse. |
| P6-VAL | Con la información posterior de la tarjeta R5, un solo desenlace puede leerse como prueba de que el modelo era bueno o malo. Cuesta separar si el problema estaba en la distribución del nivel, en la cota o en los costos, y no solo en el resultado. También hay riesgo de ajustar los parámetros para que coincidan con lo ocurrido (B67). |
| P7-EXP | Presentar a la autoridad una regla simple sin ocultar supuestos ni incertidumbre. Los grupos pueden dejar fuera lo que no saben (cota, deriva, costos subjetivos) por parecer poco convincente, o llenar la exposición de cálculo sin una regla clara. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1, parte inicial: comprender y simplificar) | 40 min | Leen el enunciado y los datos de entrada, reformulan qué se decide, quién decide y qué está en riesgo, y listan lo que falta. Definen la variable incierta, el evento crítico, el horizonte y la división por zonas, y deciden qué tarjetas solicitar y para qué. Registran los supuestos en la hoja de supuestos. | Nota de cuidado: esta tarea trata de una emergencia reciente con personas fallecidas y desplazadas. Antes de empezar, averigüe si alguien del curso tiene vínculos con la zona o ha vivido una inundación. Presente los costos como herramienta para decidir, no como el precio de una vida. Desarrollo: presenta la situación con palabras propias, sin leer la noticia, y entrega los datos de entrada. Circula y diagnostica con preguntas como qué han decidido hasta ahora, qué consideran incierto y qué les falta saber. No interviene aún con ayudas. Entrega las tarjetas R2, R3 y R4 solo cuando las piden y explican para qué. |
| Comprensión y trabajo grupal (sesión 1, parte final: matematizar y trabajar) | 50 min | Eligen una ruta (umbral de probabilidad, árbol con espera o simulación de caminata aleatoria), construyen la expresión de costo esperado y empiezan a calcular. Prueban distintos valores de deriva, dispersión y cociente de costos. | Sigue circulando y diagnostica antes de intervenir, preguntando qué modelo han elegido y qué representan sus símbolos. La ayuda mínima va primero (releer su hoja de supuestos o la pregunta del enunciado). Nunca entrega la regla, el modelo ni el resultado. Anota rutas, bloqueos y decisiones para la puesta en común. |
| Comprensión y trabajo grupal (sesión 2, parte inicial: interpretar y redactar) | 40 min | Retoman su trabajo, completan la sensibilidad del umbral y traducen el resultado a una recomendación (evacuar todo, solo la zona baja o esperar) con las condiciones en que cambia. Preparan el informe o la exposición con la regla y un gráfico del umbral. | Revisa que cada grupo tenga por escrito su recomendación y sus supuestos antes de cerrar este momento. Pregunta a cada grupo bajo qué condiciones cambiaría su decisión, sin sugerir una respuesta. Elige el orden de exposición para mostrar rutas distintas. |
| Puesta en común | 25 min | Exponen a la autoridad local simulada su regla de decisión, los supuestos y la incertidumbre. Comparan entre grupos cotas críticas, fracciones en zona baja, costos y rutas elegidas, y preguntan por las diferencias. | Modera, ordena la comparación por rutas y por supuestos y pide que justifiquen sin declarar una respuesta correcta única. Si aparece la comparación directa con Asunción, pregunta qué mide cada nivel y respecto de qué cero. |
| Validación y cierre | 25 min | Con la tarjeta R5 contrastan su recomendación con el nivel y los daños ocurridos después. Discuten si la distribución del nivel y los costos eran razonables, qué parámetro corregirían y qué límites tiene el modelo (falta de datos históricos, costos subjetivos). | Antes de la sesión, completa R5 con el nivel publicado después por la Dirección de Meteorología e Hidrología de Paraguay, citando la fuente. Entrega R5 solo después de que cada grupo haya dejado su recomendación por escrito, y aclara que esos datos no se usan para construir el modelo. Orienta el cierre hacia los límites y los ajustes, no hacia quién acertó. Cierra con la regla de decisión como producto central de la tarea. |

**Agrupamiento.** Grupos pequeños y estables durante las dos sesiones, para que cada integrante pueda verbalizar y defender supuestos. Se recomienda mezclar a quienes se sienten más cómodos con la probabilidad con quienes lo están menos con la lectura del contexto.

**Roles.** Cada grupo reparte estos roles y los rota entre sesiones: quien solicita información y la lee al grupo, quien registra supuestos y decisiones en la hoja, quien calcula o simula, y quien prepara la comunicación a la autoridad. Cualquier integrante debe poder explicar el modelo del grupo.

**Producciones que se registran.**

- Reformulación del problema y lista de datos que faltan
- Hoja de supuestos, con registro de las tarjetas solicitadas
- Expresiones de costo esperado, umbral o árbol de decisión
- Cálculos o simulación y tabla de sensibilidad del umbral
- Recomendación redactada con condiciones y valores de parámetros
- Informe o exposición con regla de decisión, gráfico del umbral y advertencias
- Comparación con la información posterior (R5) y lista de límites

**Tecnología.** Se permite calculadora, planilla de cálculo o un programa estadístico para P4-WM: calcular probabilidades de la normal, simular la caminata aleatoria con deriva y construir la tabla y el gráfico de sensibilidad. También sirve para el gráfico del umbral en P7-EXP. No se usa para decidir qué es incierto, la cota crítica, los costos relativos ni la elección del modelo (P1-MRS a P3-MM), ni para interpretar y recomendar (P5-INT), porque esas decisiones corresponden a los estudiantes.

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · ruta esperada

| Campo | Valor |
|---|---|
| Corridas | N4_AA_r1 |
| Perfil del grupo | Tramo U, nivel N4, estilo AA. |
| Ruta observada | P3-MM → P2-RM → P3-MM → P4-WM → P2-RM → P4-WM → P3-MM → P4-WM → P6-VAL → P2-RM → P4-WM → P6-VAL → P5-INT → P7-EXP |
| Supuestos que emergieron | solo la población de zona baja (N_b) está en riesgo; costo de evacuar lineal por persona más un costo fijo c_f; mortalidad esperada m si no se evacúa; valor monetario v por vida; costo de desconfianza c_d solo si la crecida no llega; valores de prueba c = 50 USD, c_d = 20, v = 1.000.000, m = 0,001; esperar solo si el pronóstico mejora antes de T − t |
| Modelo al que llegaron | umbral de valor esperado |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Es el escenario más cercano a la ruta R1: el grupo no se queda con un solo valor para la vida, sino que despeja un umbral de probabilidad y lo recalcula con varios valores de los parámetros. Frente a E3 y E4, el curso ve que la sensibilidad es parte de la respuesta: el umbral depende casi todo de la mortalidad supuesta, y eso lleva a pedir el dato de muertes en crecidas pasadas. También muestra que la desconfianza solo pesa si la crecida no llega, lo que cambia la forma del umbral, y que un umbral en la indiferencia indica parámetros mal estimados y no una conclusión.

**Extracto de diálogo simulado.**

> **Fran:** Ojo que si sumás c_d·(1−p), el umbral cambia: p·m·v > c + c_d(1−p) da p* = (c + c_d)/(m·v + c_d), ya no c/(m·v). Calculémoslo con varios valores de m y v, y ahí vemos si el pronóstico lo supera.  
> **Cami:** Tenés razón, se me pasó que el p·c_d también va al otro lado. Probemos con c = 50 USD, c_d = 20, v = 1.000.000 y m = 0,001: p* = 70/(1000+20) ≈ 0,07, o sea que con un 7% de probabilidad ya convendría evacuar.  
> **Fran:** El cálculo cierra, 70/1020 ≈ 0,069, pero fijate que m es un número inventado: con m = 0,0001, m·v = 100 y p* = 70/120 ≈ 0,58, o sea que el umbral cambia un montón. Entonces habría que pedir datos de cuánta gente murió en crecidas anteriores en zonas bajas para ajustar m.  

### E2 · umbral de costo con peor caso

| Campo | Valor |
|---|---|
| Corridas | N1_AA_r1 |
| Perfil del grupo | Tramo U, nivel N1, estilo AA. |
| Ruta observada | P1-MRS → P3-MM → P4-WM → P3-MM → P2-RM → P4-WM → P5-INT → P3-MM → P6-VAL → P3-MM → P2-RM → P3-MM → P7-EXP → P3-MM → P5-INT → P6-VAL → P7-EXP |
| Supuestos que emergieron | costo de evacuar proporcional al número de personas; solo una fracción f de la población está en zona de riesgo; la probabilidad de inundación varía por zona (más alta en zonas bajas); velocidad de subida del río constante; usar la velocidad máxima registrada como peor caso; solo se puede esperar si el tiempo hasta la cota crítica supera el tiempo de evacuación; nivel proyectado H = 10,55 + v_máx × horas de lluvia |
| Modelo al que llegaron | umbral de costo |
| Dónde se trabaron y cómo se destrabaron | B23: Resolución entre pares (peer). Al pasar de los supuestos a la regla de espera, Cami no sabe cómo fijar el margen de seguridad y propone uno arbitrario. Fran sugiere no inventarlo y calcular el tiempo disponible con la velocidad de subida más alta, pidiendo el registro de las peores horas; Cami lo acepta y lo convierte en la condición de espera. |

**Qué aprende el curso.** El grupo llega a una regla por zona, en la que lo que cambia entre zonas es la probabilidad. Luego, sin datos de probabilidad, agrega un criterio de peor caso con proyección lineal, cercano a R4, y lo distingue explícitamente del criterio probabilístico. Comparado con E1, el curso discute qué se pierde al reemplazar la probabilidad por un peor caso y cómo se elige un margen sin inventarlo.

**Extracto de diálogo simulado.**

> **Cami:** Entonces la regla sería: si t = (cota crítica − 10,55) / v es mayor que el tiempo de evacuación T, con un margen de seguridad, se puede esperar; si no, hay que evacuar ya. Pero no sé cómo elegir ese margen, ¿le ponemos algo como el doble de T?  
> **Fran:** Capaz en vez de inventar el "doble", calculamos t con la velocidad más alta que podría tener el río, algo como v_máx, y pedimos que ese t siga siendo mayor que T. Igual no sé qué v_máx usar, ¿pediríamos cuánto subió en las peores horas de estos días?  
> **Fran:** Sí, agregala: horas de lluvia del pronóstico. Ojo que H con v_máx es el peor caso, así que "cota < H" es evacuar por las dudas y no es exactamente p ≥ c/C; ¿lo aclaramos en lo que entregamos?  

### E3 · umbrales escalonados sin probabilidad

| Campo | Valor |
|---|---|
| Corridas | N1_VV_r1 |
| Perfil del grupo | Tramo U, nivel N1, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P6-VAL → P7-EXP → P6-VAL → P5-INT → P7-EXP |
| Supuestos que emergieron | la zona baja se inunda primero; el camino de salida puede cortarse antes de que se mojen las casas; las muertes son irreversibles y los costos se recuperan; evacuar sin necesidad reduce la confianza de la gente; la crecida avanza por franjas desde el río; hay que dejar tiempo de evacuación antes de que se corte el camino |
| Modelo al que llegaron | umbrales escalonados |
| Dónde se trabaron y cómo se destrabaron | B23: Resolución entre pares (peer). Fran plantea que no sabe cómo comparar el costo de evacuar con el riesgo de muertes sin saber cuánto subirá el río. Cami propone la imagen de una balanza y pedir la probabilidad a partir de crecidas anteriores; Fran lo acepta y lo agrega a la lista de datos, aunque el grupo no llega a escribir una expresión matemática. |

**Qué aprende el curso.** El grupo hace una buena simplificación (franjas, corte del camino, tiempo de evacuar, pérdida de confianza) pero matematiza poco: la decisión queda en alturas de alarma por franja, sin costo esperado. Frente a E1 y E2, el curso ve que los mismos supuestos pueden llevar a una regla cualitativa o a un umbral de probabilidad, y discute qué aporta pasar de la balanza a una desigualdad. También muestra cómo el argumento de la confianza modera la opción de evacuar a todos sin datos.

**Extracto de diálogo simulado.**

> **Fran:** Sí, anotémoslo: "4) caminos de salida, 5) albergues y capacidad". [anoto en el cuaderno] Y también me quedé pensando en el costo: ¿cómo comparamos lo que cuesta evacuar con el riesgo de que alguien muera, si no sabemos cuánto va a subir el río?  
> **Cami:** Mmm, yo lo imagino como una balanza: de un lado el costo de evacuar, que es seguro, y del otro la posibilidad de que el agua llegue y haya muertos. ¿Y si pedimos qué probabilidad hay de que llegue a cierta altura, por ejemplo con crecidas de años anteriores?  
> **Fran:** Sí, me gusta lo de la balanza, y lo de crecidas de años anteriores sirve para ver qué tan seguido llega a esa altura. [anoto: "6) crecidas anteriores: cuánto subió y cuándo"] Pero si la probabilidad es chica y las muertes serían muchas, ¿igual evacuamos? No sé cómo se decide eso.  
> **Fran:** Mmm, puede ser, pero si evacuamos a todos sin datos y el agua no llega, la gente capaz que no hace caso la próxima. Yo pondría: sin datos, sacamos la zona baja ya y miramos el río cada pocas horas, y si sigue subiendo, evacuamos a todos. ¿Lo escribimos así?  

### E4 · semáforo sin validación

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1 |
| Perfil del grupo | Tramo U, nivel N2, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P5-INT → P3-MM → P7-EXP → P5-INT → P7-EXP → P2-RM |
| Supuestos que emergieron | riesgo de un barrio = probabilidad de que llegue el agua × gente que vive ahí; no se pone precio a las vidas; umbral (límite) para evacuar un barrio; el límite baja si quedan pocas horas antes de que se corte el camino; la probabilidad la daría el servicio de pronóstico del río |
| Modelo al que llegaron | umbral de riesgo |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo evita poner precio a la vida y mide el riesgo como probabilidad por personas expuestas, con un semáforo cuyo límite baja si el camino puede cortarse pronto. Es la única corrida que no pasa por validar: no revisa de dónde sale el límite ni contrasta su regla, y la duda sobre el origen de la probabilidad aparece recién después de entregar. Comparado con E1, el curso ve que un umbral sin costos queda sin criterio para fijar el límite, y que validar significa revisar supuestos y parámetros antes de recomendar.

**Extracto de diálogo simulado.**

> **Cami:** Yo no le pondría precio a las vidas, mejor al lado de cada barrio bajo anotaría "probabilidad de que llegue el agua × gente que vive ahí". [dibujo: ese número escrito junto a cada barrio] ¿Y si evacuamos donde ese riesgo sea alto, aunque cueste?  
> **Fran:** Me parece bien, pero ¿cuánto es "alto"? [dibujo: al lado de un barrio bajo, "0,3 × 2.000 = 600 personas"] Capaz podemos poner un límite, y si el número lo pasa evacuamos ese barrio, y si queda cerca esperamos y miramos cómo sube el río.  
> **Cami:** DE ACUERDO. Aunque me quedo con una duda: de dónde sacamos la probabilidad, habría que pedirla al servicio de pronóstico del río, ¿no?  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B23 | 2/6 | 33 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B23 | Pregunten primero qué han escrito hasta ahora y qué es lo que no saben decidir. Reconozcan que la lista de supuestos de Alberdi ya está avanzada y que lo que falta es pasarla a una comparación entre evacuar y esperar. Si el grupo se queda en palabras, como pasó en E3 con las alturas de alarma, pídanles que digan qué cosa es segura y qué cosa es incierta. | Hagan un dibujo o un esquema de la situación: el río, la zona baja, la zona alta y el camino de salida. Marquen en él qué ocurre si evacuan y qué ocurre si no evacuan, según llegue o no llegue el agua. Anoten al lado qué dato falta en cada caso. | ¿Qué cosa cuesta seguro y qué cosa solo ocurre si el agua llega? ¿Cómo podrían poner eso en una sola comparación sin inventar un número que no tienen? En E2 el grupo destrabó esto al no fijar un margen arbitrario y pedir el registro de las peores horas del río. En E3 pensaron en una balanza y en pedir crecidas de años anteriores. | Ofrezcan los recursos R2 (tendencia reciente del río) y R4 (consecuencias de cada decisión), y R3 si aún no conocen la geografía de Alberdi. Pídanles que nombren con símbolos cada costo y cada pérdida, y que decidan qué incertidumbre del nivel del río van a representar. La expresión que compara las decisiones la escriben ellos, no el docente. |
| B12 | Pregunten cómo reformularían el problema con sus palabras y qué creen que tiene que decidir la autoridad de Alberdi. Reconozcan lo que ya identificaron y pidan que señalen qué no entienden todavía de la situación. | Hagan una lista con tres columnas: qué se decide, quién decide y qué está en riesgo. Escriban aparte qué datos faltan para decidir. | ¿Es lo mismo la situación de Alberdi que la de otras ciudades donde el río también subió? ¿Qué decisiones distintas a evacuar o no evacuar a toda la ciudad pueden tomar las autoridades? | Entreguen el recurso R3 para que el grupo sitúe qué parte de la ciudad está más expuesta. Si hay dudas sobre la lectura de 10,55 metros, recuerden que no se puede comparar el nivel con el de otra estación sin conocer su referencia. Aun así, la formulación de la decisión es del grupo. |
| B34 | Pregunten qué supuestos ya tienen escritos y qué cantidad quieren calcular con ellos. Valoren la simplificación hecha y pidan que digan qué parte todavía no se puede expresar con símbolos. | Escriban con letras cada cantidad de la situación (costo de evacuar, pérdida si el agua llega, nivel del río) y señalen cuáles son conocidas y cuáles inciertas. Un esquema con ramas para las posibilidades puede ayudar. | ¿Cómo podrían representar que no saben cuánto subirá el río? ¿Qué cosa cambia en el costo de cada decisión según suba o no suba? En E1 el grupo recalculó su regla con distintos valores de los parámetros en lugar de fijar uno solo. | Entreguen R4 si no lo han pedido y pidan que escriban, para cada decisión, qué se paga o se pierde en cada caso. Si siguen trabados, sugieran que traten el nivel máximo del río como algo aleatorio y que decidan ellos cómo describirlo. No entreguen la expresión final ni la regla. |
| B56 | Pregunten qué resultado obtuvieron y qué le dirían hoy a la autoridad. Reconozcan el cálculo hecho y pidan que digan si el resultado responde a la pregunta de la autoridad. | Escriban la recomendación en una o dos frases dirigidas a la autoridad, y debajo, los valores de los parámetros que la sostienen. | ¿Qué cambiaría en la recomendación si el río subiera más rápido o más lento de lo supuesto? ¿Qué decisión corresponde a cada zona de Alberdi? En E4 el grupo no revisó de dónde salía su límite antes de entregar, y la duda apareció después. | Pidan que completen la frase "recomendamos evacuar, evacuar solo la zona baja o esperar, siempre que…" con las condiciones que ya aparecen en su propio trabajo. Si todavía no hay sensibilidad, sugieran que prueben otros valores de los parámetros más inciertos. No digan qué recomendación es la correcta. |
| B67 | Pregunten cómo comprobarían que su recomendación fue razonable y qué información les gustaría tener para eso. Reconozcan que revisar el modelo es parte del trabajo y no un error. | Hagan una lista de lo que el modelo supone y marquen qué supuestos son los más débiles. Ordenen esa lista de más a menos dudoso. | ¿Qué dato posterior a la decisión les permitiría saber si la probabilidad estimada y la decisión fueron razonables? ¿Qué parámetro corregirían primero si no coincide con lo ocurrido? | Entreguen el recurso R5 solo cuando el grupo ya tenga su recomendación escrita. Pídanles que comparen lo ocurrido con su predicción y que anoten qué parámetro corregirían y qué límites tiene su modelo. No les digan qué debió salir. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E3 (umbrales escalonados sin probabilidad): se parte de la solución más cualitativa para que todos puedan entrar. Sirve para anticipar y hacer visibles los supuestos de Alberdi (zona baja, corte del camino, confianza de la gente) antes de hablar de cálculo.
2. Segundo E4 (semáforo sin validación): se monitorea una solución que mide el riesgo sin poner precio a la vida y que no pasó por validar. Permite discutir de dónde sale el límite y qué falta antes de recomendar.
3. Tercero E2 (umbral de costo con peor caso): se secuencia una solución más cuantitativa que usa la proyección lineal y el peor caso. Se conecta con E3 y E4 al preguntar qué se pierde al reemplazar la probabilidad por un peor caso y cómo se elige un margen sin inventarlo.
4. Último E1 (umbral de valor esperado): se selecciona al final para conectar todo en un umbral de probabilidad con sensibilidad a los parámetros. El docente no presenta su ruta propia antes que estas, y la compara con E1 solo después de que el curso haya discutido los escenarios anteriores.

### Preguntas

- ¿Qué supuestos hicieron que cada escenario llegara a una regla distinta? ¿Cuál es el más discutible?
- En E3 la decisión quedó en alturas de alarma. ¿Qué aporta pasar de la balanza a una desigualdad, y qué se pierde si no se hace?
- En E2 se usa la velocidad más alta registrada como peor caso. ¿Qué diferencia hay entre evacuar por las dudas y evacuar porque la probabilidad es suficiente?
- En E4, ¿de dónde sale el límite para evacuar un barrio y quién debería fijarlo? ¿Qué habrían revisado antes de entregar?
- En E1 el resultado cambia mucho según la mortalidad supuesta. ¿Qué dato pediríamos para ajustarla y qué haríamos mientras no lo tengamos?
- ¿Qué ruta es más simple y cuál es más cuidadosa con la incertidumbre? ¿En qué condiciones basta la más simple?
- ¿Es válido comparar el nivel de Alberdi con el de otra ciudad por el solo valor de la lectura? ¿Qué importa realmente para decidir?
- ¿Bajo qué condiciones cambiaría su recomendación entre evacuar todo, evacuar solo la zona baja o esperar?

### Contraste con la evidencia independiente

Después de que cada grupo haya fijado su decisión, entreguen la tarjeta R5. La tarjeta no trae el dato: el docente la completa antes con el nivel que alcanzó el río en Alberdi, publicado después por la Dirección de Meteorología e Hidrología de Paraguay, y cita la fuente. Pidan que cada grupo compare esa información con su probabilidad estimada y su recomendación, y que diga si habrían sido razonables. Luego deben indicar qué parámetro corregirían (deriva, dispersión, cota crítica) y qué límites tuvo su modelo. Aclaren que estos datos no se usan para construir el modelo, sino solo para contrastarlo. No agreguen cifras ni datos sin fuente.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** Variante hacia abajo (nivel S): usarla si el grupo no maneja probabilidad ni distribución normal, o si en la primera sesión no logra pasar de la lectura a un modelo (bloqueo B23 o B34). Se entrega como dato que la decisión es entre dos escenarios, que la crecida llegue a las zonas bajas o no, y la pregunta pide comparar los costos de evacuar y de no evacuar en cada uno, sin modelar la evolución del nivel ni la probabilidad. Corresponde a las rutas de comparación de escenarios y proyección lineal con margen, y se debe avisar al grupo de que no distingue entre un escenario muy probable y uno poco probable. Variante hacia arriba: no existe (es null), así que no hay una versión más exigente que entregar. Si un grupo avanza rápido, se le puede pedir, dentro de la misma tarea, más sensibilidad de parámetros, o que compare el árbol con espera y la simulación, sin cambiar el enunciado.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa breve con otra noticia, donde se decide entre dos opciones con costos distintos y un resultado incierto. Se pide solo reformular la decisión, nombrar lo incierto y escribir supuestos, sin calcular. También ayuda practicar el pedir información con un propósito antes de recibirla, y distinguir un dato de una lectura de otra estación o fuente. En una secuencia, esta tarea sirve como parte de una secuencia avanzada, no como primera experiencia: por el nivel universitario, las dos sesiones y el uso de probabilidad, no es una iniciación. Puede servir de diagnóstico de la capacidad de simplificar y validar solo si el grupo ya conoce el ciclo de modelación. La variante hacia abajo es la puerta de entrada para grupos sin esa experiencia.

**Tarea siguiente.** No definida.

## 9. Materiales

| Material | Archivo |
|---|---|
| tarea_pdf | tarea.pdf |
| recursos_tarjetas | recursos.pdf |
| notebook | escenarios.ipynb |
| icono | icono.svg |

## 10. Trazabilidad

| Paso | Registro |
|---|---|
| Noticia | https://www.cooperativa.cl/noticias/mundo/paraguay/muertos-por-inundaciones-en-paraguay-ya-suman-al-menos-30/2026-12-28/162826.html |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 23/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-29) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-29) |
| Commit | — |

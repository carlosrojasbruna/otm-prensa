# Guía docente · ¿Cuántos nombres hay que revisar para creerle a la cifra?

Tarea `2026-12-verificar-cifra-de-liberados` · guía versión 1 · 2026-12-16. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Cuántos nombres hay que revisar para creerle a la cifra? |
| Noticia | France 24 (español), «Delcy Rodríguez anuncia indultos para más de 1.000 detenidos en Venezuela», 2026-12-14, https://www.france24.com/es/am%C3%A9rica-latina/20261214-delcy-rodr%C3%ADguez-anuncia-indultos-para-m%C3%A1s-de-1-000-detenidos-en-venezuela |
| Nivel principal | U |
| Variantes | S |
| Contenidos | probabilidad hipergeométrica y binomial; inferencia y tamaño muestral; estadística bayesiana; diseño de muestreo |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 24/24 |
| Versión y fecha | v1 · 2026-12-16 |
| Cambios | rev. 2 de la guía: correcciones de la revisión humana 2 (Carlos Rojas Bruna): «al menos 1.500» y «9.000 personas» con casos archivados, como dice la nota; E2 y la intervención de B12 ajustadas a lo que registran las corridas. |

## 1. Meta de la clase (C1)

Se quiere observar cómo los estudiantes convierten la pregunta '¿cuántos nombres hay que revisar para creerle a la cifra oficial de 1.500 liberados?' en un plan de verificación defendible. Interesa ver si definen qué es una discrepancia, si eligen una selección aleatoria y no los casos más visibles, si fijan la regla de decisión antes de revisar y si tratan de forma explícita a las personas no ubicables.

**Contenido.** Probabilidad hipergeométrica y binomial, inferencia y tamaño muestral, estadística bayesiana y diseño de muestreo, aplicados a una lista finita de nombres con proporción desconocida de discrepancias.

**Subcompetencias de modelación.**

- Comprender la situación y definir unidad, población y discrepancia (P1-MRS)
- Simplificar: decidir cómo escoger los nombres, qué tolerancia aceptar, cuántas verificaciones permite el presupuesto y cómo tratar la no respuesta (P2-RM)
- Matematizar la verificación como muestreo de una población finita con proporción desconocida (P3-MM)
- Trabajar el modelo: calcular tamaños de muestra y probabilidades de error para distintos planes (P4-WM)
- Interpretar cada plan como recomendación concreta y criterio de creíble o no creíble (P5-INT)
- Validar con información posterior de Foro Penal, simulación con listas ficticias y peor caso para la no respuesta (P6-VAL)
- Comunicar plan, regla de decisión y limitaciones (P7-EXP)

**Meta social.** Trabajo cooperativo en grupos pequeños con verbalización de supuestos: cada grupo debe justificar ante otros por qué su plan es creíble y reconocer los límites de lo que concluye. Se busca que discutan con argumentos probabilísticos y no con la autoridad de la fuente.

**Evidencia que se recoge.**

- Definición escrita de unidad, población, discrepancia y pregunta de verificación (P1-MRS)
- Hoja de supuestos y de información solicitada: presupuesto, orden de la lista, forma de verificar cada nombre (P2-RM)
- Expresión de la probabilidad de no detectar discrepancias o de la distribución posterior del parámetro (P3-MM)
- Tabla de tamaños de muestra y probabilidades de error para cada plan (P4-WM)
- Recomendación con tamaño de muestra y criterio de creíble o no creíble en lenguaje del contexto (P5-INT)
- Simulación con listas ficticias, análisis de sensibilidad para la no respuesta y comparación con los informes de Foro Penal (P6-VAL)
- Informe breve con plan, justificación probabilística y advertencias, más la exposición oral (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Estimación de proporción con margen de error | S2 | Intervalo para una proporción con aproximación normal y corrección por población finita. |
| R2 | Plan de aceptación sin discrepancias | U | Probabilidad hipergeométrica (o binomial) de no observar discrepancias; se elige n para que esa probabilidad sea menor que 0,05 si la proporción real supera 0,05. |
| R3 | Inferencia bayesiana | U | Beta-binomial: posterior Beta(1 + x, 1 + n − x) y regla de decisión basada en P(θ > 0,05 \| datos). |
| R4 | Muestreo con no respuesta | U | Cotas de peor caso: los no ubicados se cuentan como discrepancias, o se modela la no respuesta con una probabilidad de ubicar a cada persona. |

### Modelo inadecuado (RX)

Revisar un diez por ciento fijo de la lista (o los nombres más fáciles de ubicar o más conocidos) y extrapolar al total. Falla porque la precisión depende del tamaño absoluto de la muestra y de la selección aleatoria, no de un porcentaje de la población; una muestra de casos visibles sesga la estimación y subestima las discrepancias.

### Solución de referencia

1) Fijar N = 1.500 nombres y definir discrepancia. 2) Elegir tolerancia y confianza. 3) Plan A, estimación de proporción: n0 = z²·p(1-p)/e² con p = 0,5, e = 0,05 y z = 1,96, que da 385; con corrección por población finita n = 385/(1 + 384/1.500) ≈ 307. 4) Plan B, aceptación sin discrepancias: si la proporción real de discrepancias fuera de al menos 5 %, la probabilidad de no ver ninguna en n nombres es aproximadamente 0,95^n; para que sea menor que 5 %, n ≈ 59 (algo menos con el cálculo hipergeométrico exacto). 5) Plan C, bayesiano: con previa Beta(1, 1) y x discrepancias en n revisados, la posterior es Beta(1 + x, 1 + n − x); por ejemplo con n = 100 y x = 0, P(θ > 0,05) ≈ 0,006. 6) Tratar la no respuesta: acotar en el peor caso contando los no ubicados como discrepancias. 7) Comparar planes según costo y riesgo, y fijar la regla de decisión antes de revisar. Resultado: Un plan defendible: muestra aleatoria de entre unos 60 nombres (regla de aceptación con cero discrepancias para tolerancia del 5 %) y unos 300 (estimación con margen de más o menos 5 puntos), con regla de decisión fijada de antemano y tratamiento explícito de la no respuesta.

**Rango aceptable.** Tamaño de muestra entre unos 60 y unos 400 nombres según tolerancia, confianza y método; lo esencial es que la muestra sea aleatoria, la regla se fije antes y la no respuesta se trate explícitamente.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Es probable que no precisen qué se verifica. Pueden confundir verificar la noticia con verificar que cada nombre corresponda a una persona efectivamente excarcelada. También pueden tratar el conteo de Foro Penal (319 detenidos) como una refutación directa de la cifra de 1.500 liberados sin definir antes qué cuenta como discrepancia. Cuesta fijar unidad, población y pregunta (bloqueo previsto B12). |
| P2-RM | La tentación es revisar un porcentaje fijo de la lista o los nombres más conocidos o más fáciles de ubicar, y extrapolar al total, que es el modelo inadecuado de la tarea. Pueden no pedir la información que está a solicitud (forma de verificar cada nombre, presupuesto, orden de la lista) y dejar sin supuesto explícito la tolerancia de error, el nivel de confianza y el trato a quienes no se logra ubicar (bloqueo previsto B23). |
| P3-MM | Cuesta ver la verificación como muestreo de una población finita con proporción desconocida de discrepancias. Es difícil elegir entre hipergeométrica, binomial o beta-binomial y expresar como probabilidad la idea de 'no detectar nada aunque haya problemas'. Algunos grupos se quedarán con una regla de tres o un porcentaje, sin un modelo probabilístico (bloqueo previsto B34). |
| P4-WM | Calcular tamaños de muestra para distintas tolerancias y confianzas exige manejar fórmulas con varios parámetros. Es frecuente fallar con la corrección por población finita, confundir margen de error con probabilidad de no detectar discrepancias, o armar una sola cuenta sin comparar planes. La tabla de planes queda incompleta o sin conexión con las reglas de decisión (bloqueo previsto B45). |
| P5-INT | El resultado numérico no se traduce en una recomendación. Pueden quedarse con un tamaño de muestra sin decir qué concluir ante cada resultado posible (ninguna discrepancia, una o varias). También pueden redactar en lenguaje técnico y no en el del contexto: cifra creíble o no creíble (bloqueo previsto B56). |
| P6-VAL | Validar se reduce a mirar si el número 'parece razonable'. Cuesta ver que los informes de Foro Penal son otro registro y no una verdad de referencia, simular el plan con listas ficticias de proporción conocida y probar el peor caso contando a los no ubicados como discrepancias. También puede resultar tentador usar la información posterior para ajustar el tamaño de muestra, y no para contrastar (bloqueo previsto B67). |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1) | 65 min | Leen el enunciado y los recursos de entrada (afirmación oficial y conteo de Foro Penal). Definen unidad, población y discrepancia. Deciden cómo escoger los nombres, qué tolerancia y confianza aceptar y cómo tratar a quienes no se logra ubicar. Piden por escrito la información que consideren necesaria. Empiezan a plantear un modelo de muestreo y a explorar tamaños de muestra. | Circula y diagnostica: pregunta qué han decidido, qué supuestos están usando y por qué. Entrega las tarjetas a solicitud (forma de verificar cada nombre, presupuesto, orden de la lista) solo cuando el grupo las pide. Registra qué ruta intenta cada grupo y dónde se traba. No corrige ni entrega reglas, modelo o resultado. |
| Puesta en común (sesión 1) | 25 min | Cada grupo presenta en pocas frases su definición de discrepancia, su forma de escoger los nombres y sus supuestos sobre la no respuesta. Contrastan las diferencias entre grupos y las anotan. | Modera y ordena las decisiones en la pizarra sin evaluar cuál es la correcta. Hace visible la diferencia entre escoger al azar y escoger los casos más visibles, a partir de lo que dijeron los propios grupos. Pregunta con qué información se decidió cada cosa. |
| Comprensión y trabajo grupal (sesión 2): cálculo, interpretación y simulación | 50 min | Completan el modelo y calculan tamaños de muestra y probabilidades de error para distintos planes. Fijan la regla de decisión antes de revisar. Redactan la recomendación (cuántos nombres, qué concluir con cada resultado). Preparan una simulación del plan con listas ficticias y prueban el peor caso para la no respuesta. | Sigue circulando y diagnosticando con preguntas abiertas: qué plan comparan, qué pasa si aparece una discrepancia, cómo tratan a los no ubicados. Ofrece primero la ayuda mínima, como volver a la hoja de supuestos, y no entrega fórmulas ni resultados. Toma nota de los bloqueos que aparecen. |
| Validación y cierre | 40 min | Piden y usan la tarjeta con información posterior de Foro Penal para contrastar lo que concluyó su plan. Comparan con los resultados de la simulación. Cierran el informe breve y exponen plan, regla de decisión y limitaciones. | Entrega la tarjeta de contraste cuando se solicita y pregunta qué se puede y qué no se puede concluir al compararla con el plan. Modera las exposiciones y cierra señalando qué hizo diferente cada ruta y qué advertencias comparten, sin dar nota ni puntaje. |

**Agrupamiento.** Grupos pequeños y estables durante las dos sesiones, para que haya discusión de supuestos y verbalización. La puesta en común y la exposición final son con todo el curso.

**Roles.** Dentro de cada grupo: quien gestiona los supuestos y las solicitudes de información; quien calcula y registra la tabla de planes; quien vigila que lo calculado responda a la pregunta del contexto y redacta la recomendación. Los roles rotan entre la sesión 1 y la sesión 2 para que todos justifiquen decisiones.

**Producciones que se registran.**

- Definición escrita de unidad, población, discrepancia y pregunta de verificación
- Hoja de supuestos y de información solicitada
- Expresión del modelo de muestreo (probabilidad de no detectar discrepancias o distribución posterior)
- Tabla de tamaños de muestra y probabilidades de error por plan
- Recomendación con regla de decisión fijada de antemano
- Simulación con listas ficticias y análisis de sensibilidad para la no respuesta
- Informe breve con plan, justificación probabilística y advertencias, más exposición oral

**Tecnología.** Se permite calculadora, hoja de cálculo o software estadístico para el cálculo de tamaños de muestra y probabilidades (P4-WM) y para la simulación con listas ficticias (P6-VAL). No se usa para decidir qué se verifica, cómo se escogen los nombres, qué tolerancia se acepta ni cómo se trata la no respuesta (P1-MRS a P3-MM): esas decisiones las toma el grupo y las deja escritas antes de calcular. Tampoco debe usarse para interpretar los resultados (P5-INT).

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · ruta esperada

| Campo | Valor |
|---|---|
| Corridas | N3_AA_r1, N4_AA_r1 |
| Perfil del grupo | Tramo U, nivel N3, estilo AA (N3_AA_r1); tramo U, nivel N4, estilo AA (N4_AA_r1). |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P4-WM → P3-MM → P2-RM → P3-MM → P6-VAL → P4-WM → P7-EXP |
| Supuestos que emergieron | p = 0,5, confianza 95 %, margen 5 %; corrección por población finita; muestra aleatoria simple sin repetición; no ubicados contados como no verificados (cotas mínima y máxima); definición de liberado (libertad plena vs. cautelares); umbral de 95 % fijado antes de ver los datos |
| Modelo al que llegaron | estimación de proporción |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Muestra la ruta R1 completa. Primero se separa la población de las personas liberadas de la de los casos archivados. Luego se justifica el tamaño con margen y confianza, y no con un porcentaje de la lista. La regla de decisión se fija antes de revisar y la no respuesta se acota con cotas mínima y máxima. En N4_AA_r1 aparece además una validación del propio modelo: con proporciones cercanas a uno la aproximación normal falla, y el grupo cambia a Clopper-Pearson o a la regla del tres. El cruce con los 319 de Foro Penal funciona como control extra y no reemplaza la muestra. Sirve de referencia para comparar los escenarios donde el tamaño o el criterio quedaron sin justificar. Ninguna de estas corridas llegó a las rutas de aceptación sin discrepancias ni bayesiana.

**Extracto de diálogo simulado.**

> **Fran:** Ya, 385 y con la corrección por población finita queda n = 385/(1 + 384/1500) ≈ 306. Pero ojo, ¿qué proporción estaríamos estimando? Si el criterio es "está libre sí o no", habría que fijar un umbral, por ejemplo qué porcentaje de verificados nos haría dudar de la cifra.  
> **Fran:** Para escogerlos numeraría la lista del 1 al 1.500 y sortearía 306 números con la calculadora, sin repetir. Ojo con los que no responden: si los botamos sesgamos, así que yo los contaría como "no verificados", no como libres.  
> **Fran:** Ojo, con los no verificados como "no libres", un p̂ bajo no prueba que mientan. Diría que es creíble si el límite inferior del intervalo supera 0,90, dudosa si el superior queda bajo 0,95, y si no, no concluyente.  

### E2 · modelo inadecuado

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1 |
| Perfil del grupo | Tramo U, nivel N2, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P2-RM → P7-EXP → P6-VAL |
| Supuestos que emergieron | muestra al azar de toda la lista; los no ubicados se cuentan aparte como sin confirmar, sin reemplazarlos; umbral de 90 % confirmados para decir creíble; los 319 de Foro Penal se revisan completos |
| Modelo al que llegaron | umbral porcentual |
| Dónde se trabaron y cómo se destrabaron | B23: Quedó sin resolver. El grupo eligió unos 100 nombres porque le pareció que ya se vería algo, pero no encontró cómo justificar si ese tamaño alcanza. Siguió adelante con el criterio de confirmados y el cruce con Foro Penal, sin resolver esa duda. |

**Qué aprende el curso.** Es un modelo inadecuado observado, distinto del previsto en la tarea: aquí la muestra sí es aleatoria y los no ubicados se cuentan aparte, sin reemplazarlos. La falla está en otra parte: el tamaño y el umbral se fijan por intuición, sin un modelo que relacione tamaño de muestra con margen de error. Al compararlo con E1, el curso ve que una buena decisión de selección no basta. Hay que matematizar la incertidumbre por muestreo para que el criterio de creíble tenga sentido.

**Extracto de diálogo simulado.**

> **Fran:** Sí, me parece, empecemos por las 1.500. Pero ¿cuántos nombres revisamos? Yo me imagino que con unos 100 al azar, sacados de toda la lista y no solo los primeros, ya se vería algo, aunque no sé si alcanza.  
> **Cami:** Yo también pensaría en unos 100 al azar, pero me da duda si alcanza. [dibujo: una caja con 1.500 papelitos y yo sacando 100 sin mirar] ¿Y si de esos 100 solo logramos ubicar a 60, qué hacemos con los otros 40 que no responden?  
> **Fran:** DE ACUERDO. Aunque me quedó una duda: ¿100 de verdad alcanza?, porque quizás habría que pedir también cuántos de los 1.500 ya sabemos que salieron antes de la ley.  

### E3 · bloqueo en simplificar

| Campo | Valor |
|---|---|
| Corridas | N1_AA_r1 |
| Perfil del grupo | Tramo U, nivel N1, estilo AA. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P4-WM → P2-RM → P4-WM → P2-RM → P3-MM → P6-VAL → P3-MM → P4-WM → P2-RM → P6-VAL → P2-RM → P7-EXP |
| Supuestos que emergieron | la lista corresponde a los 1.500 liberados; confianza 95%; p = 0,5; margen de error 5% y luego 10%; tasa de respuesta de la mitad; p̂ calculada solo con quienes responden; no respondientes reportados aparte |
| Modelo al que llegaron | intervalo de proporción |
| Dónde se trabaron y cómo se destrabaron | B12: Se destrabó entre pares. Las dos estudiantes no sabían si la población eran las 1.500 personas, los 9.000 casos o los 319 de Foro Penal. Fran propuso pedir información adicional sobre cuál es la lista. Cami propuso suponer provisoriamente que es la de los 1.500 mientras llega esa respuesta, y con ese supuesto declarado pudieron avanzar. |

**Qué aprende el curso.** Muestra que definir la población es una decisión de modelación y no un dato obvio. El grupo destraba la confusión pidiendo información y declarando un supuesto provisorio. Su ruta vuelve muchas veces a simplificar, porque cada número del cálculo obliga a revisar supuestos: el margen, la tasa de respuesta y el umbral, que reconocen haber inventado. Para comparar con E1 y E4, el curso puede discutir una decisión con consecuencias: calcular p̂ solo con quienes responden y reportar aparte a los no respondientes, en vez de acotar con peor y mejor caso.

**Extracto de diálogo simulado.**

> **Fran:** Ya, pero ¿cuál sería la población, los 1.500 que dicen que salieron? Porque los 319 son los que Foro Penal dice que siguen presos, entonces no sé si son la misma lista.  
> **Cami:** Mmm, tienes razón, no sé si son la misma lista. Yo diría que la lista sería la de los 1.500 que dicen que salieron, y los 319 serían para comparar, ¿o los 9.000 casos archivados también entran?  
> **Fran:** Ya, pero los 9.000 son casos archivados, no sé si son personas distintas o es el mismo caso contado varias veces. Yo pediría información adicional: ¿la lista que consigue el equipo es la de los 1.500, la de los 9.000 o la de los 319?  
> **Cami:** Sí, pidamos eso, y también si cada nombre trae fecha de salida o de archivo. Mientras tanto supongamos que la lista es la de los 1.500, y ahí veamos cuántos revisar, ¿te parece?  

### E4 · bloqueo en matematizar

| Campo | Valor |
|---|---|
| Corridas | N1_VV_r1 |
| Perfil del grupo | Tramo U, nivel N1, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P4-WM → P6-VAL → P7-EXP → P6-VAL → P7-EXP → P6-VAL |
| Supuestos que emergieron | muestra al azar, no los fáciles de ubicar; los que no responden se dejan como no verificados; peor caso: ningún no verificado salió; mejor caso: todos salieron; la proporción observada en la muestra se extrapola a los 1.500; criterio de decisión fijado antes de revisar; números de respuesta inventados (120 de 200 responden, 108 confirman) |
| Modelo al que llegaron | proporción con cotas |
| Dónde se trabaron y cómo se destrabaron | B23: Se destrabó entre pares. Fran cuestionó que el umbral propuesto saliera de la nada. Cami respondió que la alternativa también era vaga. El grupo acordó decidir antes de revisar cuánta diferencia aceptar.; B34: Quedó sin resolver. Fran notó que faltaba un margen por haber sacado solo una parte de la lista, pero no supo calcularlo. Cami desvió la atención hacia la no respuesta, y el margen por muestreo quedó anotado como pendiente en la entrega. |

**Qué aprende el curso.** Muestra que tratar la no respuesta con cotas de peor y mejor caso es una buena decisión, pero no reemplaza un modelo de la variabilidad muestral. El grupo distingue dos fuentes de incertidumbre, los no ubicados y el azar del muestreo, y solo logra cuantificar la primera. Al compararlo con E1, el curso ve qué agrega matematizar con un intervalo. También ve por qué el criterio de creíble queda vago si no se fija numéricamente antes de revisar.

**Extracto de diálogo simulado.**

> **Cami:** Ese sería el margen: peor caso 108 de 200 es 54%, o sea unos 810 de 1.500, y mejor caso 188 de 200 es 94%, unos 1.410. [dibujo: barra de 1.500 con una raya en 810 y otra en 1.410] ¿Eso sirve o falta otro margen por haber sacado solo 200?  
> **Fran:** Yo creo que sí falta otro margen, porque si sacáramos otros 200 papelitos de la bolsa, quizás saldría un porcentaje un poco distinto. Pero no sé cómo se calcula eso, ¿y no es que la raya de 810 a 1.410 ya es tan ancha que igual no podríamos decir nada?  
> **Cami:** Mira la barra: lo gordo es la parte de los que no contestan, no tanto lo de haber sacado solo 200. [dibujo: la barra con la zona de "no verificados" pintada fuerte] ¿Y si pedimos los registros de tribunales para ubicar a esos y así achicar el rango?  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B12 | 1/6 | 17 % |
| B23 | 2/6 | 33 % |
| B34 | 1/6 | 17 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B12 | Pregunten primero: «¿Qué lista creen que consigue el equipo y qué quieren comprobar con ella?». Escuchen qué han hecho. Reconozcan que dudar sobre qué población se revisa es una duda razonable en esta tarea. | Pidan que escriban en una línea qué es una unidad (un nombre), qué es la población y qué sería una discrepancia. Un dibujo de la lista y de lo que se quiere verificar también sirve. | Pregunten: «Las cifras del enunciado (al menos 1.500 personas liberadas, 9.000 personas con casos archivados y 319 detenidos de Foro Penal), ¿hablan de las mismas personas? ¿Cuál de ellas es la lista que se va a revisar y cuál sirve para comparar?». Pidan también que digan cuándo un nombre contaría como discrepante, no ubicable o confirmado. | Sugieran que pidan información adicional sobre cuál es la lista y que, mientras llega la respuesta, declaren un supuesto provisorio y sigan con él, como hizo el grupo de E3. Pueden ofrecer la tarjeta R3 (cómo se verifica cada nombre) para fijar qué significa confirmar. No les digan cuántos nombres revisar ni qué método usar. |
| B23 | Pregunten: «¿Cuántos nombres piensan revisar y cómo los escogerían? ¿Qué les hace dudar de que alcance?». Reconozcan que esa duda es el punto de partida y no un error (el grupo de E2 la tuvo y no la resolvió). | Propongan un dibujo de la situación, por ejemplo una bolsa con papelitos numerados y alguien que saca algunos sin mirar. Pidan además una lista de supuestos: cómo se escoge, qué se hace con quienes no responden y cuánta diferencia se acepta antes de revisar. | Pregunten: «Si sacaran otra muestra del mismo tamaño, ¿daría el mismo resultado? ¿Qué relación hay entre cuántos nombres revisan y cuánto podrían equivocarse al juzgar la cifra?». Pidan que fijen el criterio de creíble antes de revisar, como hizo el grupo de E4 tras cuestionar un umbral que salía de la nada. | Ofrezcan la tarjeta R4 (tope de verificaciones según el presupuesto) y la tarjeta R5 (orden de la lista), para que decidan con ese dato cómo escoger. Pidan que nombren qué cantidad desconocida de la lista quieren conocer y qué cantidad observarán en los nombres revisados, y que escriban cómo se relacionan. No les den la fórmula, el modelo ni un tamaño de muestra. |
| B34 | Pregunten: «¿Qué han calculado hasta ahora y qué incertidumbre queda sin cubrir?». Valoren que hayan distinguido la parte de los no ubicados, como en E4, y animen a mirar también la otra fuente de incertidumbre. | Pidan que lo representen con una barra de la lista completa o con papelitos sacados de una bolsa, y que marquen qué parte de la incertidumbre viene de los que no responden y cuál de haber revisado solo una parte de la lista. | Pregunten: «Si sacaran otra muestra de la misma lista, ¿qué esperan que cambie? ¿Cómo cambiaría eso si revisaran muchos más nombres o muchos menos? ¿Qué expresión les permitiría hablar de ese margen y no solo del rango de la no respuesta?». | Sugieran que busquen una herramienta para cuantificar la variabilidad por haber revisado solo una parte de la lista, y que comprueben qué tan bien funciona con una simulación pequeña con una lista ficticia de proporción conocida de discrepancias. Aun así, no escriban ustedes la expresión ni entreguen un tamaño de muestra o un resultado. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E3 (anticipar y monitorear): se presenta cómo el grupo se bloqueó al definir la población y la destrabó pidiendo información y declarando un supuesto provisorio. Así el curso comparte el punto de partida antes de comparar cifras.
2. Segundo E2 (seleccionar): es el modelo inadecuado observado. La muestra es aleatoria y los no ubicados no se reemplazan, pero el tamaño y el umbral se fijan por intuición. Se muestra antes que la ruta esperada para que el curso detecte la falla por sí mismo.
3. Tercero E4 (secuenciar): usa cotas de peor y mejor caso para la no respuesta, pero deja pendiente el margen por muestreo. El curso ve qué parte de la incertidumbre quedó sin cuantificar.
4. Cuarto E1 (conectar): la ruta esperada, con el tamaño justificado por margen y confianza, la regla fijada antes y la no respuesta acotada. Se conecta con E2 y E4 para mostrar qué agrega matematizar la variabilidad muestral. El docente no presenta su propia ruta antes de que el curso haya comparado estos escenarios.

### Preguntas

- ¿Qué lista y qué población asumió cada grupo? ¿Cambia la conclusión si la población es otra?
- ¿Por qué E2 escogió unos 100 nombres y qué argumento permitiría decir si alcanza o no?
- ¿Qué supuestos sobre la selección y los no ubicados hay en cada escenario? ¿Qué pasa con una muestra de casos visibles o fáciles de ubicar?
- ¿Qué diferencia hay entre la incertidumbre por no respuesta y la incertidumbre por haber revisado solo una parte de la lista? ¿Cuál cubrió cada grupo?
- ¿Cuánto cambia la conclusión según cómo se trate a los no ubicados (cotas de peor y mejor caso, o contarlos aparte)?
- ¿Qué plan es más eficiente en nombres revisados? ¿A qué costo en riesgo?
- ¿Por qué conviene fijar antes de revisar el criterio de creíble, dudosa o no concluyente?
- ¿En qué casos falla la aproximación normal, como notó el grupo de N4_AA_r1 en E1? ¿Qué otros enfoques quedan por explorar, como la aceptación sin discrepancias o el enfoque bayesiano que ninguna corrida de E1 alcanzó?
- ¿Por qué revisar un porcentaje fijo de la lista no es lo mismo que justificar un tamaño de muestra?

### Contraste con la evidencia independiente

Contrasten la conclusión de cada plan con los informes posteriores de Foro Penal sobre excarcelaciones y presos políticos (tarjeta R6), que no se usaron para fijar el tamaño de la muestra. Pregunten si lo que el plan concluyó sobre la cifra oficial es coherente con lo que esos informes muestran, sin agregar datos que no estén en ellos. Se puede comparar con el cruce con los 319 de Foro Penal usado en E1, que sirve como control extra y no reemplaza la muestra. Además, pidan simular cada plan con listas ficticias de proporciones conocidas de discrepancias, para ver si la regla de decisión las detecta. Cierren con la prueba del peor caso para la no respuesta: ¿se mantiene la conclusión si los no ubicados se cuentan como discrepancias?

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** Variante hacia abajo (S2): úsela si el grupo no domina probabilidad hipergeométrica, binomial o inferencia, o si al terminar la primera sesión aún no ha podido plantear un modelo de muestreo. Mantiene el mismo contexto y la misma pregunta de fondo, pero pide estimar qué proporción de la lista debería revisarse con una regla simple de proporciones y margen de error, sin exigir tratamiento de la no respuesta ni comparación de enfoques. Corresponde a la ruta de estimación de proporción con margen de error. Variante hacia arriba: no existe (es null). Si el grupo avanza más rápido, no hay una variante con otro enunciado. La tarea de nivel U ya incluye el plan de aceptación, el enfoque bayesiano y el muestreo con no respuesta; puede pedirse comparar esas rutas con más detalle, pero eso no es una variante de la tarea.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa breve con una lista pequeña de otro contexto, donde tengan que decidir cuántos elementos revisar y escribir sus supuestos antes de calcular, sin entregarles fórmulas. Así practican definir qué cuenta como discrepancia y justificar cómo escogen los casos. Esta tarea es una iniciación avanzada dentro de una secuencia de modelación, no un diagnóstico: exige varias decisiones y rutas distintas, y funciona mejor cuando los estudiantes ya han trabajado con probabilidad e inferencia.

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
| Noticia | https://www.france24.com/es/am%C3%A9rica-latina/20261214-delcy-rodr%C3%ADguez-anuncia-indultos-para-m%C3%A1s-de-1-000-detenidos-en-venezuela |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 24/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-16) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-16) |
| Commit | — |

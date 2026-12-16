# Guía docente · ¿Sirven los perros para encontrar drogas en un festival?

Tarea `2026-12-perros-detectores-festival` · guía versión 1 · 2026-12-16. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Sirven los perros para encontrar drogas en un festival? |
| Noticia | The Guardian, «Experts say sniffer dogs encourage harmful drug taking at festivals. NSW police is keeping them anyway», 2026-12-15, https://www.theguardian.com/australia-news/2026/dec/15/sydney-epik-festival-deaths-nsw-police-drug-sniffer-dogs-pill-testing-ntwnfb |
| Nivel principal | S (S2) |
| Variantes | S; U |
| Contenidos | porcentajes y proporcionalidad; probabilidad condicional; estimación; análisis de sensibilidad |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 24/24 |
| Versión y fecha | v1 · 2026-12-16 |
| Cambios | rev. 2 de la guía: correcciones de la revisión humana 2 (Carlos Rojas Bruna): asistentes en un solo día, nota de cuidado, el 30 % como supuesto, E2 y orden de la puesta en común. |

## 1. Meta de la clase (C1)

Observar cómo los grupos interpretan el «30 % de precisión» de los perros detectores (una cifra dicha antes en un tribunal, que aquí funciona como supuesto y no como una medición hecha en el festival Epik), deciden qué parte de las 11 acusaciones atribuyen a señales de perros, estiman a cuánta gente se revisó sin hallazgo y contrastan su modelo con las 127 muestras del servicio de análisis. También interesa ver si explicitan supuestos y si su recomendación a la comisión de salud declara límites.

**Contenido.** Porcentajes y proporcionalidad, estimación y análisis de sensibilidad con escenarios. La probabilidad condicional queda como contenido de la variante hacia arriba.

**Subcompetencias de modelación.**

- Comprender la situación y distinguir qué cuenta como acierto del perro (P1-MRS)
- Simplificar: elegir datos y formular supuestos explícitos, incluida la fracción de acusaciones originada en perros (P2-RM)
- Matematizar: relacionar señales, hallazgos y porcentaje de asistentes con incógnitas definidas (P3-MM)
- Trabajar con porcentajes y razones y comparar escenarios con distintos valores del supuesto (P4-WM)
- Interpretar los resultados como personas revisadas sin hallazgo y como parte de la droga presente que se detecta (P5-INT)
- Validar contra evidencia independiente (127 muestras, tarjeta R4) y probar si el resultado cambia con otros supuestos (P6-VAL)
- Comunicar una recomendación con cifras, supuestos y límites (P7-EXP)

**Meta social.** Trabajo cooperativo en pequeños grupos con verbalización de supuestos y desacuerdos. Cada grupo asesora a una comisión de salud y debe defender su recomendación ante otros grupos.

**Evidencia que se recoge.**

- Escrito del grupo con sus palabras sobre qué cuenta como acierto del perro y qué pregunta responderán (P1-MRS)
- Hoja de supuestos explícitos y registro de las tarjetas pedidas (R2, R3, R4) (P2-RM)
- Ecuación o tabla de frecuencias con incógnitas definidas (P3-MM)
- Cálculos con porcentajes y razones y tabla de escenarios con al menos dos valores del supuesto (P4-WM)
- Frases que interpretan cada resultado en el contexto del festival (P5-INT)
- Comparación escrita entre el modelo y las 127 muestras, con sensibilidad a los supuestos (P6-VAL)
- Informe o presentación con recomendación, supuestos y datos que faltarían (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Tabla de frecuencias | S1 | Hallazgos = 0,3 por señales; se despeja señales con las 11 acusaciones y se resta para obtener revisiones sin hallazgo. |
| R2 | Escenarios con fracción p | S2 | Señales = 11 p / 0,3 para p entre 0,5 y 1; se compara con el total de asistentes. |
| R3 | Cobertura frente a las muestras | S2 | Razón entre acusaciones por señal de perro y muestras analizadas, 11 / 127, con análisis de qué pasa si hay más de una muestra por persona. |
| R4 | Modelo probabilístico con sensibilidad y especificidad | U | Probabilidad condicional (Bayes) con prevalencia estimada desde las muestras, sensibilidad y especificidad supuestas del perro y su valor predictivo. |

### Modelo inadecuado (R5)

Interpretar 30 % de precisión como que el perro se equivoca con el 70 % de los 20.000 asistentes (14.000 revisiones erróneas). La precisión se aplica solo a las personas marcadas, no a todos los asistentes, y el resultado sobreestima enormemente las revisiones sin hallazgo.

### Solución de referencia

1) Interpretar 30 % como la fracción de señales que terminan en hallazgo. 2) Suponer que las 11 acusaciones vienen de señales de perro (o una fracción p de ellas). 3) Señales estimadas = 11 / 0,3, aproximadamente 37. 4) Revisiones sin hallazgo = 37 menos 11, aproximadamente 26. 5) Porcentaje de asistentes revisados = 37 / 20.000, aproximadamente 0,18 %. 6) Cobertura: si cada una de las 127 muestras es de una persona distinta con droga, los perros llevaron a acusación a 11 de al menos 127, alrededor de 9 %. 7) Recomendar sopesando el costo de revisar sin hallazgo, la baja cobertura y los efectos sobre las conductas de consumo señalados por los expertos. Resultado: Aproximadamente 37 señales, unas 26 revisiones sin hallazgo (0,18 % de los asistentes) y una cobertura de cerca de 9 % como cota superior de lo que los perros encuentran. La recomendación depende del criterio (reducir daño, incautar droga, costo para los asistentes).

**Rango aceptable.** Si entre la mitad y la totalidad de las acusaciones vienen de perros: entre 18 y 37 señales, entre 13 y 26 revisiones sin hallazgo, y cobertura entre 4 % y 9 %. Cualquier recomendación argumentada con estos órdenes de magnitud y supuestos explícitos es aceptable.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Es probable que el «30 % de precisión» se lea como un porcentaje sobre todos los asistentes y no solo sobre las personas marcadas por el perro. Esa lectura lleva al modelo inadecuado de 70 % de error sobre los 20.000 asistentes (14.000 revisiones erróneas). También puede cuesta separar las dos preguntas del enunciado, la eficacia para encontrar droga y la gente revisada sin motivo, y reducirlas a una sola (bloqueo B12). |
| P2-RM | Cuesta decidir qué hacer con los datos que no encajan directamente. Los grupos pueden dar por hecho que las 11 acusaciones vinieron todas de perros sin decirlo, o ignorar las 127 muestras por parecer ajenas a la pregunta. Tampoco es evidente que haya que suponer que cada muestra es de una persona distinta ni que cada asistente pasa una sola vez por la entrada. Algunos grupos no pedirán R2 ni R3 y avanzarán con huecos sin declarar (bloqueo B23). |
| P3-MM | Falta de práctica para pasar de «30 % de las señales terminan en hallazgo» a una relación con una incógnita definida. Se puede usar 20.000 como base del 30 %, o dejar la relación en palabras sin nombrar qué es señal y qué es hallazgo. Hay que decidir cuál cantidad se conoce y cuál se busca (bloqueo B34). |
| P4-WM | Operar con porcentajes cuando la incógnita es el total y no la parte: se puede multiplicar donde corresponde dividir o viceversa. Los grupos pueden quedarse con un solo valor del supuesto en vez de armar una tabla de escenarios. Pueden aparecer también errores al restar para obtener las revisiones sin hallazgo, o al comparar cantidades muy distintas en magnitud (bloqueo B45). |
| P5-INT | Se corre el riesgo de dejar resultados como números sueltos sin decir a cuántas personas corresponden en el festival. Los dos porcentajes del problema (la proporción de asistentes revisados y la cobertura sobre las muestras) pueden confundirse entre sí o con el 30 % de partida (bloqueo B56). |
| P6-VAL | Los grupos pueden dar por buena la respuesta porque los cálculos cuadran, sin contrastarla con una evidencia independiente. No siempre se ve que las 127 muestras sirven para comprobar si el modelo es plausible, ni que la tarjeta R4 es la que permite compararlas con la misma entrada. Tampoco es obvio que haya que variar los supuestos para ver si la conclusión se sostiene (bloqueo B67). |
| P7-EXP | No se declara un bloqueo probable en esta fase. La dificultad prevista es que la recomendación depende del criterio elegido (reducir daño, incautar droga, costo para los asistentes). Los grupos pueden dar una opinión sin apoyarla en sus cifras, o presentar cifras sin decir qué supuestos las sostienen ni qué datos faltarían. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1) | 80 min | Leen el enunciado y la tarjeta de entrada R1. Cada grupo escribe con sus palabras qué cuenta como acierto del perro y qué pregunta responderá. Anotan en una hoja los supuestos que necesitan y piden las tarjetas que consideren útiles (R2, R3). Después eligen una ruta, definen incógnitas y empiezan a calcular. | Antes de empezar, tiene presente que la tarea parte de dos muertes ocurridas días antes en el festival: presenta el caso como una pregunta de política pública, no pide ni discute experiencias personales sobre consumo y ofrece conversar aparte con quien lo necesite. Presenta la situación sin resolver el problema. Entrega R2, R3 y, más adelante, R4 solo cuando un grupo las pida. Circula y diagnostica preguntando «¿qué han hecho hasta ahora?» y «¿qué significa ese número en el festival?». Anota qué ruta sigue cada grupo y qué bloqueos aparecen. En este momento no corrige ni da pistas. |
| Registro de supuestos y estado (cierre de sesión 1) | 10 min | Cada grupo deja por escrito sus supuestos, la relación que planteó y lo que le falta. Guardan la hoja para la sesión siguiente. | Recoge las hojas. Revisa qué supuestos explicitaron y qué rutas aparecen, y elige qué contrastes mostrar en la puesta en común. No valida resultados. |
| Comprensión y trabajo grupal (sesión 2) | 35 min | Retoman la hoja de supuestos. Terminan los cálculos con al menos dos valores del supuesto, escriben qué significan los resultados en el festival y los contrastan con las 127 muestras. Piden R4 si la necesitan. | Circula y diagnostica. Pregunta qué han hecho y por qué. Si un grupo está bloqueado, la ayuda mínima es una pregunta sobre su propia hoja; entrega la tarjeta solicitada cuando la pidan. No da la regla, el modelo ni el resultado. |
| Puesta en común | 25 min | Algunos grupos con rutas distintas presentan en pocos minutos sus supuestos, su modelo y su resultado. El resto compara qué cambia según el supuesto adoptado y pregunta por lo que no entiende. | Elige grupos con rutas contrastantes (tabla de frecuencias, escenarios con fracción p, cobertura frente a las muestras) y, si aparece, el modelo que aplica el 30 % a todos los asistentes. Modera con preguntas como «¿a quiénes se aplica ese porcentaje?». No declara cuál es la respuesta correcta. |
| Validación y cierre | 30 min | Cada grupo contrasta su modelo con las 127 muestras y con R4, revisa si su conclusión cambia con otros supuestos y redacta su recomendación a la comisión de salud con cifras, supuestos y datos que faltarían. | Pide que cada recomendación nombre su criterio (reducir daño, incautar droga, costo para los asistentes) y sus límites. Cierra recogiendo lo que fue más difícil en el ciclo y relacionándolo con las fases P1-MRS a P7-EXP. No evalúa con nota ni puntaje. |

**Agrupamiento.** Grupos de tres o cuatro estudiantes que se mantienen en las dos sesiones, para que la hoja de supuestos tenga continuidad y todos puedan verbalizar sus decisiones.

**Roles.** Un portavoz que presenta en la puesta en común, un secretario que mantiene la hoja de supuestos y la tabla de escenarios, y un verificador que pregunta «¿cuenta como acierto?» y «¿de qué es ese porcentaje?». Los roles rotan entre sesiones.

**Producciones que se registran.**

- Escrito sobre qué cuenta como acierto y qué pregunta se responderá
- Hoja de supuestos con registro de las tarjetas pedidas (R2, R3, R4)
- Ecuación o tabla de frecuencias con incógnitas definidas
- Tabla de escenarios con al menos dos valores del supuesto
- Frases de interpretación de cada resultado en el contexto del festival
- Comparación escrita entre el modelo y las 127 muestras, con sensibilidad
- Informe o presentación de la recomendación con supuestos y datos faltantes

**Tecnología.** Se permite calculadora y hoja de cálculo para los cálculos y la tabla de escenarios (P4-WM) y para repetirlos con otros supuestos al validar (P6-VAL). La herramienta no reemplaza las decisiones de modelación: la interpretación del 30 %, los supuestos y la recomendación los escriben los estudiantes. No se usan asistentes de IA para plantear o resolver el modelo.

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · ruta esperada

| Campo | Valor |
|---|---|
| Corridas | N4_VV_r1 |
| Perfil del grupo | Tramo S2, nivel N4, estilo VV. |
| Ruta observada | P1-MRS → P4-WM → P5-INT → P4-WM → P6-VAL → P5-INT → P6-VAL → P7-EXP |
| Supuestos que emergieron | precisión = fracción de alertas que llevan droga; las 11 acusadas provienen de alertas del perro; las 127 muestras corresponden a personas distintas (como caso supuesto); interpretación alternativa: precisión como sensibilidad |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Muestra el recorrido previsto en las rutas R1 y R3: el grupo fija qué significa la precisión, estima alertas y revisiones sin hallazgo, y luego valida contra las muestras del servicio de análisis, declarando que supone personas distintas. También deja escrita la interpretación alternativa (precisión como sensibilidad) y cómo cambiaría el cálculo. Al compararlo con E2 y E4, el curso ve que la validación con las muestras exige un supuesto explícito sobre cuántas personas hay detrás de ellas, y que la recomendación debe decir de qué interpretación depende la estimación.

**Extracto de diálogo simulado.**

> **Cami:** Buena, me cuadra: [dibujo: 37 circulitos, 11 pintados y 26 vacíos] o sea como 7 de cada 10 alertas son falsas. Pero ojo, si "precisión" fuera otra cosa, como que el perro detecta solo 30 % de los que llevan droga, el cálculo cambiaría, así que habría que pedir ese dato.  
> **Fran:** Ojo, que 127 muestras no son 127 personas, una misma persona puede traer varias. Pero si fueran distintas, 11/127 ≈ 9 % y el perro se pierde a casi todos, así que pidamos alertas totales, revisados y cuántas personas hay tras las muestras.  

### E2 · bloqueo en matematizar

| Campo | Valor |
|---|---|
| Corridas | N1_AA_r1 |
| Perfil del grupo | Tramo S2, nivel N1, estilo AA. |
| Ruta observada | P1-MRS → P3-MM → P4-WM → P6-VAL → P2-RM → P3-MM → P4-WM → P3-MM → P5-INT → P7-EXP |
| Supuestos que emergieron | 30 % de precisión = 30 de cada 100 marcas del perro tenían droga; las 11 acusaciones corresponden a los aciertos (30 %) de las marcas del perro (luego cuestionado) |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | B23: Quedó sin resolver. El grupo intuye que las muestras analizadas revelan droga que los perros no encontraron, pero no sabe cómo relacionarlas con las 11 acusaciones. Calcula las acusaciones sobre el total de asistentes, duda de que sirva para comparar y termina reemplazando el modelo por una lista de datos que pedir. La entrega se apoya solo en la fracción de marcas sin droga. |

**Qué aprende el curso.** Ninguna corrida cayó en el modelo inadecuado previsto (aplicar el error a todos los asistentes); este escenario muestra otra debilidad observada. El grupo fija que 70 de cada 100 marcas no llevan droga, pero no estima cuántas marcas hubo ni logra convertir la sospecha sobre las muestras en una relación matemática, y por eso su recomendación no usa la cobertura. Contrastado con E1, el curso ve que falta decidir qué cantidad se compara con las acusaciones (las muestras, no los asistentes) y qué supuesto lo permite.

**Extracto de diálogo simulado.**

> **Fran:** Sí, pidamos eso, porque si en las 127 muestras había mucha droga, quizás los perros se les escapan a muchos. Pero no sé cómo sacar eso con una cuenta, ¿tú sabes cómo compararlo con los 11?  
> **Cami:** Mmm, no sé bien, pero podríamos sacar el porcentaje: 11 / 20.000 = 0,00055, o sea 0,055 %, y después ver qué porcentaje de las 127 muestras tenía droga. ¿Eso se podría comparar o no tiene sentido porque no sabemos cuánta gente llevaba pastillas?  
> **Fran:** Mmm, no sé si tiene sentido comparar, porque el 0,055 % es sobre las 20.000 personas y las 127 muestras son otra cosa, pero igual calculémoslo para ver. ¿Y si mejor pedimos también cuánta gente llevaba droga en total, para ver cuántos se les escaparon a los perros?  

### E3 · bloqueo en simplificar

| Campo | Valor |
|---|---|
| Corridas | N1_VV_r1 |
| Perfil del grupo | Tramo S2, nivel N1, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P4-WM → P5-INT → P2-RM → P3-MM → P4-WM → P5-INT → P6-VAL → P5-INT → P7-EXP → P6-VAL → P7-EXP |
| Supuestos que emergieron | 30 % = fracción de alertas del perro que tienen droga; las 11 acusaciones provienen de alertas del perro; las 127 muestras corresponden a personas distintas (provisional); escenario alternativo: 127 muestras de unas 60 personas |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | B12: Se resolvió dentro del grupo (self). En los primeros turnos no sabían qué significa la precisión ni sobre quiénes se mide. Cami decide que el porcentaje se refiere a las veces que el perro se sienta frente a alguien, y el dibujo de la fila permite avanzar. Más adelante, el dibujo de dos filas les sirve para separar la precisión (entre las alertas) de la cobertura (entre quienes llevaban droga). |

**Qué aprende el curso.** Muestra que la traba inicial es de interpretación, no de cálculo: hasta que el grupo decide sobre qué población se mide el porcentaje, no puede elegir datos. Una vez destrabado, recorre varias vueltas y prueba un escenario alternativo para las muestras (menos personas), lo que es análisis de sensibilidad. Comparado con E1, el curso ve que una representación (las dos filas) puede reemplazar el vocabulario técnico para distinguir precisión de cobertura.

**Extracto de diálogo simulado.**

> **Cami:** Uf, a ver... yo me imagino la entrada del festival con una fila enorme y el perro olfateando a todos. Lo de "precisión de 30 %" no sé bien qué significa, ¿que acierta 3 de cada 10 veces que se sienta frente a alguien?  
> **Fran:** Yo también lo entendí así: me imagino al perro sentándose frente a 10 personas, y en 3 hay droga y en las otras 7 no llevan nada. Pero no sé si eso es lo que dice el 30 %, ¿no habrá que preguntar a cuántos revisan en total?  
> **Cami:** Sí, preguntemos eso. Pero fíjate que si el perro se sienta frente a 10 y en 3 hay droga, eso ya es otra cosa: yo creo que el 30 % es de las veces que se sienta, de cada 10 alertas, 3 tenían droga de verdad. ¿Dibujamos la fila de 20.000 con las 11 acusaciones?  
> **Fran:** Ah, creo que sí, son dos cosas distintas: arriba es "de las alertas, cuántas tenían droga" (30 %), y abajo es "de los que llevaban, cuántos encontró el perro" (9 %). ¿Entonces el perro acierta poco en las dos filas, o sirve más para una cosa que para la otra?  

### E4 · bloqueo al interpretar las muestras

| Campo | Valor |
|---|---|
| Corridas | N3_AA_r1 |
| Perfil del grupo | Tramo S2, nivel N3, estilo AA. |
| Ruta observada | P1-MRS → P4-WM → P6-VAL → P5-INT → P6-VAL → P2-RM → P5-INT → P6-VAL → P5-INT → P6-VAL → P7-EXP |
| Supuestos que emergieron | 30 % es la fracción de marcas del perro que llevan droga; los 11 acusados fueron todos aciertos del perro; las 127 muestras son voluntarias y no comparables directamente con los 11 |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | B56: Se resolvió entre pares (peer). Fran interpreta las muestras como casos con droga. Cami objeta que son muestras examinadas y entregadas voluntariamente, y Fran acepta la corrección. El grupo descarta la comparación directa con las acusaciones y pasa a pedir datos de sensibilidad. |

**Qué aprende el curso.** Muestra la decisión opuesta a E1 frente a la misma evidencia: este grupo juzga que las muestras no son comparables y renuncia a estimar la cobertura, aunque su crítica es legítima. Su recomendación queda condicionada a datos que faltan y suma un criterio nuevo, el trato a los revisados. Al contrastar E1 y E4, el curso discute que validar no es solo calcular: hay que declarar qué supuesto vuelve utilizable una evidencia, o justificar por qué no lo es.

**Extracto de diálogo simulado.**

> **Fran:** Yo creo que las 127 muestras sirven para comparar: el análisis de pastillas encontró 127 casos con droga, y los perros solo 11 acusados entre 20.000. Pero ojo, no sabemos cuántas de esas 127 tenían sustancias peligrosas, habría que pedir ese dato.  
> **Cami:** Ahí no sé, Fran: 127 es cuántas muestras examinaron, no cuántas tenían droga, y además la gente las lleva voluntariamente. Entonces no es comparable con los 11 de los perros, ¿pedimos cuántas salieron con sustancias peligrosas?  
> **Fran:** Tienes razón, me equivoqué: 127 son muestras examinadas, no casos con droga, y además es voluntario, así que no se compara directo con los 11. Sí pidamos cuántas salieron peligrosas, y también cuánta gente llevaba droga en total, porque sin eso no sabemos cuántos consumidores los perros no detectaron.  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B12 | 1/6 | 17 % |
| B23 | 1/6 | 17 % |
| B56 | 1/6 | 17 % |
| B67 | 1/6 | 17 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B12 | Pregunten: «¿Con sus palabras, qué cuenta como acierto del perro y a quiénes se refiere el 30 %?». Escuchen antes de ayudar. Si ya tienen una idea, pídanles que la escriban y vean si se sostiene con el enunciado. | Que hagan un dibujo de la entrada del festival: la fila de asistentes, el perro y las personas a las que se sienta delante. Que anoten al lado qué significa el 30 % en el dibujo. En E3 el dibujo de la fila fue lo que permitió avanzar. | Pregunta orientadora: «¿Sobre qué grupo de personas se calcula el 30 %: sobre todos los que asistieron o sobre otro grupo? ¿Qué dato del enunciado les ayuda a decidir?». Que digan qué pregunta quieren responder: eficacia para encontrar droga y personas revisadas sin motivo. | Último recurso: ofrezcan la tarjeta R2, que explica cómo se usan los perros en la entrada. Pídanles que, con esa tarjeta, escriban ellos mismos de qué grupo de personas hablan al decir 30 %. No les digan qué grupo es ni qué se calcula con él. |
| B23 | Pregunten: «¿Qué datos de los cuatro del enunciado han usado y para qué? ¿Cuál no saben cómo usar?». Reconozcan lo que sí relacionaron, como la sospecha de que las muestras muestran droga que los perros no encontraron, y pídanles que la escriban. | Que armen una lista con tres columnas: lo que el enunciado dice, lo que no se sabe y lo que están suponiendo. Con esa lista deciden qué incógnita quieren calcular antes de hacer cuentas. | Pregunta orientadora: «Si comparan las 11 acusaciones con el total de asistentes, ¿qué pregunta responden? ¿Con qué otra cantidad tendría sentido compararlas para saber cuánta droga se les escapa a los perros, y qué tendrían que suponer sobre las personas detrás de esa cantidad?». Esto responde a lo observado en E2, donde el grupo calculó sobre los asistentes y dudó de que sirviera. | Último recurso: entreguen la tarjeta R3, que dice qué información no entregó la policía y que hay que estimarla, y la tarjeta R2. Pídanles que definan por escrito sus incógnitas y una relación entre ellas, sin darles la relación ni el cálculo. |
| B56 | Pregunten: «¿Qué significa cada número que obtuvieron, dicho en personas del festival? ¿Qué cuenta exactamente cada uno?». Dejen que lo digan en voz alta antes de corregir. | Que dibujen la fila de asistentes y pinten sobre ella qué grupo representa cada cifra que tienen. Que escriban una frase por resultado, empezando con «esto quiere decir que...». | Pregunta orientadora: «Las 127 muestras y las 11 acusaciones, ¿cuentan lo mismo? ¿Qué habría que suponer para poder compararlas y qué pasa si ese supuesto no se cumple?». En E4 el grupo se destrabó al distinguir muestras examinadas de casos con droga. | Último recurso: entreguen la tarjeta R4, sobre el origen de las muestras del servicio de análisis. Que decidan por su cuenta, y lo dejen escrito, si les permite comparar o no, y con qué condición. No les den la comparación ni la cifra resultante. |
| B67 | Pregunten: «¿Con qué contrastaron su resultado y qué les dice ese contraste? ¿Qué parte de su modelo les da menos confianza?». Si no han contrastado, pregunten qué evidencia independiente tienen a mano. | Que escriban, en dos columnas, lo que su modelo afirma y lo que dice la evidencia que no usaron para construirlo. Luego que marquen dónde coinciden y dónde no. | Pregunta orientadora: «Si su modelo dijera que los perros detectan casi toda la droga, ¿sería compatible con lo que muestran las muestras analizadas frente a las acusaciones? ¿Cambia su conclusión si ustedes suponen otra cosa sobre cuántas personas hay detrás de las muestras?». Es la sensibilidad que probó E3. | Último recurso: entreguen la tarjeta R4 si aún no la han pedido. Pídanles que prueben otro valor para su supuesto más débil y que escriban si su recomendación se mantiene. No les digan qué valor probar ni qué resultado debería salir. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E3 (bloqueo en simplificar). Su dibujo de la fila deja claro sobre qué grupo se mide el 30 %. Sirve para anticipar la interpretación antes de discutir cálculos. Así el curso parte de una base compartida y no de la ruta del docente.
2. Segundo E2 (bloqueo en matematizar). Muestra a un grupo que calcula las acusaciones sobre el total de asistentes y no sabe cómo compararlas con las muestras. Sirve para monitorear qué cantidad se compara con qué y por qué esa comparación quedó sin resolver.
3. Tercero E4 (bloqueo al interpretar las muestras). Frente a la misma evidencia, este grupo decide que las muestras no son comparables. Se selecciona para que el curso vea una crítica legítima y pueda discutirla antes de ver la decisión opuesta.
4. Cuarto E1 (ruta esperada). Se deja para el final para conectar: es el grupo que usa las muestras declarando el supuesto de personas distintas y deja escrita otra interpretación del 30 %. Contrasta con E4 y cierra con la idea de que la recomendación debe decir de qué supuesto depende.
5. Anticipación para el docente: ninguna corrida aplicó el 30 % a todos los asistentes. Si algún grupo del aula lo hace, preséntenlo como un modelo más y hagan que el curso lo contraste con las acusaciones y con las muestras, sin decir de entrada que está mal.

### Preguntas

- ¿Qué significa 30 % de precisión en cada grupo y sobre quiénes se mide? ¿Cambia la respuesta si se entiende de otra manera, como proponía E1?
- ¿Qué supuestos usó cada grupo sobre el origen de las 11 acusaciones? ¿Qué pasa si no todas vinieron de perros?
- ¿Las 127 muestras son 127 personas distintas? ¿Qué cambia en el modelo si no lo son?
- Entre E1 y E4, ¿quién tiene razón sobre usar las muestras? ¿Qué habría que saber para decidirlo?
- ¿Cuál modelo fue más simple de calcular y cuál responde mejor a «¿a cuánta gente revisan sin que lleve nada?»?
- ¿Qué datos faltarían para que la recomendación a la comisión de salud fuera más firme?
- ¿Qué límites tiene cada modelo? ¿Qué criterio de recomendación usarían: reducir daño, incautar droga o el costo para los asistentes?

### Contraste con la evidencia independiente

Pidan a cada grupo que contraste lo que su modelo implica sobre cuánta droga detectan los perros con las 127 muestras del servicio de análisis y con la tarjeta R4, que dice que esas personas pasaron por la misma entrada con perros. Si un modelo implica que los perros detectan casi toda la droga, es incompatible con que solo 11 personas fueran acusadas frente a 127 muestras. Después, que cada grupo diga qué supuesto sobre las personas detrás de las muestras permitió usar esa evidencia y si su recomendación se mantiene al cambiarlo. No se agregan datos nuevos: se usa solo lo que dicen la tarea y las tarjetas.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** La tarea principal está en el tramo S2. La variante hacia abajo (S1) conviene cuando, al terminar la primera sesión, los grupos siguen bloqueados en la transición P2-RM a P3-MM o aún no manejan porcentajes. Cambia así: se aclara que las personas acusadas fueron todas detectadas gracias a una señal del perro, y solo se pide estimar cuántas revisiones terminaron sin hallazgo, comparándolo en porcentaje con el total de asistentes, sin análisis de sensibilidad. Ese cambio elimina la decisión sobre qué fracción de las 11 acusaciones vino de perros, así que el docente debe tener presente que se pierde parte de P2-RM y de P6-VAL. La variante hacia arriba (U) conviene a grupos que terminan con holgura el análisis de escenarios o ya conocen probabilidad condicional. Pide un modelo probabilístico con sensibilidad y especificidad del perro, prevalencia estimada con otra fuente, análisis de sensibilidad a los supuestos y crítica de qué mide realmente el 30 %, y se discuten los costos de los errores. Ninguna de las dos variantes es null.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa breve con una noticia cotidiana que tenga datos incompletos: se pide estimar una cantidad, listar los supuestos y decir de qué es cada porcentaje que se usa. Así se practica la pregunta «¿porcentaje de qué?», que es el primer bloqueo de esta tarea, sin cálculos extensos. Esta tarea funciona como iniciación a la modelación con datos de prensa en un grupo con algún manejo de porcentajes, y como parte de una secuencia sobre estimación y sensibilidad si el grupo ya ha modelado. No sirve como diagnóstico inicial, porque supone interpretar un porcentaje, explicitar supuestos y validar contra evidencia independiente.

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
| Noticia | https://www.theguardian.com/australia-news/2026/dec/15/sydney-epik-festival-deaths-nsw-police-drug-sniffer-dogs-pill-testing-ntwnfb |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 24/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-16) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-16) |
| Commit | — |

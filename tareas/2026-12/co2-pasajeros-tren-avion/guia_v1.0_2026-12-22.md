# Guía docente · ¿Cuánto CO2 suman los pasajeros que cambiaron el tren por el avión?

Tarea `2026-12-co2-pasajeros-tren-avion` · guía versión 1 · 2026-12-22. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Cuánto CO2 suman los pasajeros que cambiaron el tren por el avión? |
| Noticia | EFE Verde, «Greenpeace: la crisis del tren impulsa los viajes en avión y agrava las emisiones», 2026-12-21, https://efeverde.com/greenpeace-la-crisis-del-tren-impulsa-los-viajes-en-avion-y-agrava-las-emisiones/ |
| Nivel principal | S (S1) |
| Variantes | P; S |
| Contenidos | estimación y órdenes de magnitud; razones y tasas; modelo lineal multiplicativo; análisis de sensibilidad informal |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 24/24 |
| Versión y fecha | v1 · 2026-12-22 |
| Cambios | — |

## 1. Meta de la clase (C1)

Cómo un grupo convierte una cifra de prensa (pasajeros aéreos adicionales entre Madrid y cuatro ciudades) en una estimación de CO2 adicional: qué supuestos explicita, cómo los justifica, cómo expresa el cálculo y cuánta confianza declara en el resultado. Interesa ver si el grupo reconoce de qué depende su estimación y si compara con una referencia externa solo después de tener la propia.

**Contenido.** Estimación y órdenes de magnitud, razones y tasas (emisión por pasajero-kilómetro), modelo lineal multiplicativo (pasajeros × distancia × emisión por pasajero-kilómetro), conversión de unidades (kilogramos a toneladas) y análisis de sensibilidad informal.

**Subcompetencias de modelación.**

- Comprender la situación y distinguir pasajero de vuelo, y emisión bruta de neta (P1-MRS)
- Simplificar: decidir qué se incluye, si se usa una ruta tipo o varias, y estimar distancia y emisión por pasajero-kilómetro (P2-RM)
- Matematizar: expresar la emisión total como producto de variables nombradas (P3-MM)
- Trabajar el modelo con unidades coherentes y probar valores extremos de cada parámetro (P4-WM)
- Interpretar el resultado como una afirmación con rango para una autoridad de transporte (P5-INT)
- Validar contrastando con la estimación publicada y revisar el supuesto que más separa ambas cifras (P6-VAL)
- Comunicar método, supuestos y limitaciones en un informe breve (P7-EXP)

**Meta social.** Trabajo cooperativo en grupos que asesoran a una autoridad de transporte: cada integrante verbaliza y defiende un supuesto, y el grupo acuerda uno por consenso antes de calcular.

**Evidencia que se recoge.**

- Reformulación escrita de la pregunta con las palabras del grupo y lista de datos que faltan (P1-MRS)
- Hoja de supuestos con valores estimados y justificados, y registro de las tarjetas pedidas (P2-RM)
- Expresión o esquema de cálculo con variables nombradas (P3-MM)
- Cálculos con unidades coherentes, valor central y rango (P4-WM)
- Frase para la autoridad con resultado, rango y parte del aumento atribuida al tren (P5-INT)
- Comparación explícita entre la estimación propia y la publicada, con el ajuste razonado de un parámetro (P6-VAL)
- Informe breve o presentación con método, supuestos, rango y limitaciones (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Ruta tipo con distancia media | S1 | E = pasajeros × distancia media × emisión por pasajero-km, con una distancia y un factor estimados. |
| R2 | Ponderación por ruta | S2 | Suma por ruta: pasajeros de Sevilla (183.750) y Málaga (205.896) con su propia distancia estimada, y el resto (141.751) con una distancia media; luego se multiplica por el factor. |
| R3 | Emisión por viaje directa | P | Se supone que un pasajero en un vuelo corto emite unos 80 kg de CO2 y se multiplica por los pasajeros adicionales. |
| R4 | Efecto neto descontando el tren | U | E neta = E bruta × (1 − razón entre la emisión por pasajero del tren y la del avión), con una fracción de pasajeros que venía del tren como parámetro. |

### Modelo inadecuado (RX)

Multiplicar los pasajeros adicionales por las emisiones de un avión completo atribuye a cada persona lo que emite todo el vuelo. Un avión lleva a cientos de pasajeros, así que el resultado se dispara por un factor del orden de cientos y queda lejos de cualquier valor verificable.

### Solución de referencia

1) Tomar los 531.397 pasajeros adicionales como viajes de un solo sentido. 2) Estimar una distancia media d de unos 400 km (rango 350 a 450 km). 3) Estimar una emisión f de unos 0,2 kg de CO2 equivalente por pasajero-km (rango 0,15 a 0,25). 4) Emisión E = pasajeros × d × f = 531.397 × 400 × 0,2 kg = 42.511.760 kg, es decir, unas 42.500 toneladas. 5) Variar d y f para obtener un rango. 6) Validar pidiendo la estimación de la organización (42.718 toneladas) y calcular que equivale a unos 80,4 kg por pasajero adicional. Resultado: Del orden de 40.000 toneladas de CO2 equivalente adicionales (valor central cerca de 42.500 toneladas, bruto, solo del vuelo).

**Rango aceptable.** Entre unas 28.000 y 60.000 toneladas con distancias de 350 a 450 km y emisiones de 0,15 a 0,25 kg por pasajero-km. En términos netos, descontando el tren, puede bajar a unas 35.000 toneladas.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Confundir pasajero adicional con vuelo adicional, o tratar la pregunta como si ya tuviera los datos completos. Cuesta ver que faltan la distancia y la emisión por persona, y que la cifra de 18,5 por ciento no basta para calcular toneladas. Bloqueo probable: B12. |
| P2-RM | No saber qué incluir: solo el vuelo o también el tren que se deja de usar, una ruta tipo o varias. Además, estimar una distancia y una emisión por pasajero-kilómetro sin un dato a mano genera inseguridad, y algunos grupos esperan que alguien les entregue los valores. Un riesgo frecuente es atribuir a cada persona lo que emite todo el avión, lo que dispara el resultado. Bloqueo probable: B23. |
| P3-MM | Pasar de una lista de supuestos a una expresión que los combine. Puede aparecer una suma en lugar de un producto, o variables sin nombrar ni unidades, de modo que no queda claro qué representa cada factor. Bloqueo probable: B34. |
| P4-WM | Mezclar unidades (kilogramos y toneladas) y no probar valores extremos de los parámetros, de modo que el resultado queda como una cifra única sin rango. Bloqueo probable: B45. |
| P5-INT | Entregar un número sin decir si es mucho o poco, ni qué parte del aumento se atribuye al tren, ni cuán segura es la estimación. Cuesta traducir el cálculo a una afirmación útil para una autoridad. Bloqueo probable: B56. |
| P6-VAL | Tratar la estimación publicada como la respuesta correcta y corregir el modelo para que coincida, en vez de comparar y buscar qué supuesto explica la diferencia. También puede no haber criterio propio para decidir si dos cifras son compatibles. Bloqueo probable: B67. |
| P7-EXP | Redactar el informe con el resultado pero sin método, supuestos ni limitaciones, de modo que la autoridad no pueda reconstruir de dónde sale la cifra. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1, parte A: comprender y simplificar) | 40 min | Leen el enunciado, reformulan la pregunta con sus palabras, listan qué datos faltan y deciden qué incluir. Estiman distancia y emisión por pasajero-kilómetro y los registran en la hoja de supuestos. Pueden pedir las tarjetas R2 y R3 cuando las necesiten. | Circula y diagnostica sin intervenir aún: pregunta qué han hecho y qué dato les falta. Entrega una tarjeta solo si el grupo la pide. No entrega valores, fórmula ni resultado. Anota quién propone y quién justifica cada supuesto. |
| Comprensión y trabajo grupal (sesión 1, parte B: matematizar y trabajar) | 40 min | Escriben la expresión o esquema de cálculo con variables nombradas, calculan un valor central con unidades coherentes y prueban valores extremos de cada parámetro para obtener un rango. | Sigue observando y registrando las rutas que aparecen (ruta tipo, ponderación por ruta, emisión por viaje). Si un grupo está bloqueado, la ayuda mínima es una pregunta: qué representa cada número que escribieron y en qué unidad está. Solo después, y con preguntas, ayuda más específica. |
| Comprensión y trabajo grupal (cierre de la sesión 1) | 10 min | Guardan hoja de supuestos, esquema de cálculo y cálculos. Anotan qué parámetro les genera más duda. | Recoge o fotografía las producciones para retomarlas en la sesión 2. No revela la estimación publicada ni evalúa los resultados. |
| Comprensión y trabajo grupal (sesión 2: interpretar) | 25 min | Retoman su trabajo y redactan una frase para la autoridad con el resultado, su rango y la parte del aumento que atribuyen al tren. Deciden si el resultado es mucho o poco y por qué. | Circula y pregunta de qué depende la estimación y qué cambiaría si un supuesto fuera distinto. No indica cuál es el supuesto que más pesa. |
| Puesta en común | 25 min | Algunos grupos con rutas distintas presentan sus supuestos, su expresión de cálculo y su rango. El resto compara qué decisiones hizo cada uno y por qué los resultados difieren o coinciden. | Modera y selecciona los grupos para que se vean al menos dos rutas distintas, y el tratamiento de la emisión bruta o neta. Pide justificar cada decisión. No declara qué modelo es correcto: eso se discute en la validación. |
| Validación y cierre (contraste con la estimación publicada) | 25 min | Piden la tarjeta R4, comparan la estimación publicada con la propia, tanto en el total como por pasajero, y deciden qué supuesto explica la diferencia. Ajustan razonadamente un parámetro y dejan constancia del cambio. | Entrega R4 solo cuando el grupo tiene su estimación escrita. Pregunta qué supuesto creen que los separa más y por qué. No dice qué parámetro corregir ni qué valor usar. |
| Validación y cierre (informe) | 15 min | Redactan o presentan un informe breve para la autoridad con método, supuestos, rango, comparación y limitaciones. | Recoge los informes. Cierra destacando qué decisiones de modelación fueron claves (supuestos, bruto o neto, rango), sin calificar a los grupos. |

**Agrupamiento.** Grupos pequeños y estables durante las dos sesiones, de modo que cada integrante pueda proponer y defender un supuesto. En la puesta en común se pasa a plenario.

**Roles.** Dentro de cada grupo, roles rotativos para sostener la verbalización: quien lee y reformula la pregunta, quien registra los supuestos y el cálculo, quien pide tarjetas al docente y quien presenta al curso. El grupo decide en conjunto cada supuesto antes de calcular.

**Producciones que se registran.**

- Hoja de supuestos con valores estimados y su justificación
- Registro de las tarjetas pedidas (R2, R3, R4) y del momento en que se pidieron
- Expresión o esquema de cálculo con variables nombradas
- Cálculos con unidades y un rango
- Frase para la autoridad con resultado, rango y parte atribuida al tren
- Comparación escrita con la estimación publicada y ajuste razonado de un parámetro
- Informe breve o presentación final con método, supuestos y limitaciones

**Tecnología.** Se permite calculadora o planilla para P4-WM (calcular y probar valores extremos) y un buscador para apoyar la estimación de distancia y de emisión por pasajero-kilómetro en P2-RM. La herramienta no decide qué incluir, cómo expresar el cálculo ni cómo interpretar el resultado. No se busca la estimación publicada por Greenpeace antes de la fase de validación: esa cifra llega con la tarjeta R4.

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · ruta esperada

| Campo | Valor |
|---|---|
| Corridas | N3_AA_r1 |
| Perfil del grupo | Tramo S1, nivel N3, estilo AA. |
| Ruta observada | P3-MM → P2-RM → P4-WM → P6-VAL → P4-WM → P7-EXP → P6-VAL |
| Supuestos que emergieron | emisión por pasajero proporcional a la distancia (e = d × k); distancia media de unos 400 km (inicialmente 500 km); distancias por ruta: Barcelona 500, Valencia 300, Sevilla 390, Málaga 430 km; k entre 0,1 y 0,2 kg CO2 por pasajero-km (valor central 0,15); promedio simple supone igual número de pasajeros por ruta; el factor k ya incluye que el avión no va lleno |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo parte de la expresión (pasajeros × emisión por pasajero) y luego descompone esa emisión en distancia × factor por pasajero-km. Revisa su propia distancia media: baja el valor inicial al recordar que Valencia está más cerca y advierte que el promedio simple supone el mismo número de pasajeros por ruta. Al compararlo con E2, el curso ve que el factor por pasajero-km ya absorbe la ocupación del avión, mientras que la ruta por vuelos la debe estimar aparte. En la transcripción el grupo no pide la estimación publicada: su validación es interna (revisar supuestos y variar k), lo que deja abierta la fase P6-VAL con la cifra externa.

**Extracto de diálogo simulado.**

> **Cami:** Sí, tienes razón: Valencia como 300, Sevilla 390 y Málaga 430, así que el promedio sería unos 400 km. Entonces e = 400 × 0,15 = 60 kg y T = 531.397 × 60 = 31.883.820 kg, unas 31.900 toneladas.  
> **Fran:** Ojo que ese promedio de 400 km supone que cada ruta aportó igual de pasajeros, y Barcelona seguro aportó más, así que quizás e sea algo mayor que 60 kg. Y la estimación depende sobre todo de k, porque si k fuera 0,1 o 0,2 el resultado cambia mucho, ¿pedimos ese dato?  
> **Cami:** DE ACUERDO, pero agreguemos que los valores de k y las distancias son supuestos nuestros y no datos, y que d × k ya incluye que el avión no va lleno. Si nos dan la información de verdad, recalculamos.  

### E2 · ruta por vuelos extra

| Campo | Valor |
|---|---|
| Corridas | N4_VV_r1 |
| Perfil del grupo | Tramo S1, nivel N4, estilo VV. |
| Ruta observada | P2-RM → P4-WM → P2-RM → P4-WM → P6-VAL → P7-EXP |
| Supuestos que emergieron | aviones de unos 180 asientos; ocupación del 80% (rango 70% a 90%); unas 2,5 t de combustible por vuelo (rango 2 a 3 t); 3 t de CO2 por tonelada de combustible; vuelos extra = pasajeros adicionales / pasajeros por vuelo |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Este grupo no usa emisión por pasajero-km: convierte pasajeros adicionales en vuelos extra dividiendo por los pasajeros por vuelo y multiplica por el CO2 de cada vuelo, que construye desde el combustible. Al dividir por la ocupación evita atribuir a cada persona la emisión de un avión completo (el modelo inadecuado de la tarea), y eso conviene hacerlo visible al curso. Además cuestiona el propio supuesto de que más pasajeros implican más vuelos, si los aviones ya iban con asientos vacíos. Comparado con E1, el curso ve que la ruta por vuelos necesita más supuestos encadenados (asientos, ocupación, combustible, CO2 por tonelada) y que cada uno ensancha el rango.

**Extracto de diálogo simulado.**

> **Fran:** Pidámoslo, pero ojo que los trayectos no miden lo mismo: Madrid-Valencia es bastante más corto que Madrid-Barcelona. Mientras llega el dato, supongamos unas 2,5 toneladas de combustible por vuelo y pidamos también cuánto CO2 sale por cada tonelada quemada.  
> **Cami:** Si fueran unas 3 toneladas de CO2 por tonelada de combustible, serían 2,5 × 3 = 7,5 t por vuelo, y 3.690 × 7,5 ≈ 27.700 toneladas. Pero ese 3 es un supuesto mío, así que pidamos el dato y dejemos un rango según la ocupación.  
> **Cami:** Buena, anotemos lo de ida y vuelta. Otra cosa: si los aviones ya iban con asientos vacíos, quizás no hicieron tantos vuelos extra, así que pidamos también cuántos vuelos más hubo, y mientras tanto digamos "entre 20.000 y 38.000 t, más o menos 28.000".  

### E3 · bloqueo al matematizar

| Campo | Valor |
|---|---|
| Corridas | N1_VV_r1 |
| Perfil del grupo | Tramo S1, nivel N1, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P4-WM → P2-RM → P4-WM → P5-INT → P7-EXP |
| Supuestos que emergieron | aviones de 150 asientos; ocupación del 80% (120 pasajeros por vuelo); entre 5 y 15 toneladas de CO2 por vuelo (central 10); la emisión depende de la distancia del vuelo |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | B23: Resolución entre pares (peer). Cami ya tiene la cantidad de vuelos extra, pero no sabe cómo seguir sin el CO2 por vuelo y pregunta si pedirlo o probar un número. Fran propone pedirlo y señala que depende del largo del viaje; con eso Cami decide probar con un valor inventado por vuelo y el grupo arma después un rango probando un valor menor y otro mayor. |

**Qué aprende el curso.** El grupo detecta que la emisión depende de la distancia, pero no la incorpora al modelo: termina usando una emisión por vuelo inventada y la distancia queda solo como comentario. Al compararlo con E1, el curso ve la diferencia entre mencionar una variable y meterla en la expresión. Su ruta no pasa por P3-MM ni por P6-VAL en la transcripción: calcula y entrega sin contrastar si las toneladas por vuelo supuestas son razonables.

**Extracto de diálogo simulado.**

> **Cami:** Sí, si van al 80% de llenos, serían 150 × 0,8 = 120 personas por vuelo, y ahí saldrían más vuelos, como 4.400. Pero igual no sabemos cuánto CO2 echa cada vuelo, ¿lo pedimos o probamos con algún número?  
> **Fran:** Pidámoslo, pero me imagino que depende de qué tan largo es el viaje, porque Madrid-Barcelona se ve más lejos que Madrid-Valencia en el mapa. ¿Pedimos cuánto CO2 echa un vuelo de esos y probamos con ese número × 4.400 vuelos?  
> **Cami:** Dale, pidámoslo, y que sea por vuelo y por distancia, tipo Madrid-Barcelona. Si no nos lo dan, probamos con un número inventado, como 10 toneladas por vuelo, y lo multiplicamos por 4.400. ¿Cuánto saldría?  
> **Fran:** [cálculo: 10 × 4.400 = 44.000] ¡Saldrían 44.000 toneladas! Pero no sé si 10 toneladas por vuelo es mucho o poco, me imagino el avión gastando un montón de combustible, ¿y si son más?  

### E4 · bloqueo en validar

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1 |
| Perfil del grupo | Tramo S1, nivel N2, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P4-WM → P2-RM → P6-VAL → P4-WM → P6-VAL → P7-EXP |
| Supuestos que emergieron | unos 150 pasajeros por vuelo (aviones de 150-180 asientos no llenos); 10 toneladas de CO2 por vuelo (variado entre 5 y 15); misma emisión para todos los vuelos; viajes de ida |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | B23: Resolución entre pares (peer). Cami duda de cómo combinar kilómetros por ruta y CO2 por kilómetro con el total de vuelos. Fran le hace ver que esos vuelos son de las cuatro ciudades juntas y ofrece dos salidas: pedir los pasajeros por ruta o usar un promedio de kilómetros. El grupo sigue adelante, aunque luego calcula con una emisión fija por vuelo.; B56: Sin resolver. Ninguna de las dos sabe si la emisión supuesta por vuelo es mucha o poca; en lugar de contrastarla, la dejan como dato a pedir y entregan el rango sin haberlo comparado con ninguna referencia. |

**Qué aprende el curso.** El grupo identifica bien de qué depende la estimación (ocupación, kilómetros, pasajeros por ruta, ida o vuelta), pero no logra juzgar si su supuesto central es razonable. Comparado con E1 y E2, el curso ve que listar fuentes de incertidumbre no equivale a validar: falta un referente con el cual contrastar, por ejemplo la emisión por pasajero que se desprende del propio supuesto o la estimación publicada, que la tarea permite pedir después de tener la propia.

**Extracto de diálogo simulado.**

> **Cami:** Ah, cierto, en el dibujo Valencia queda más cerca que Barcelona o Sevilla. Entonces pediríamos los kilómetros de cada ruta y el CO2 por kilómetro de un avión, y lo multiplicaríamos por los 3.500 vuelos, ¿o me estoy enredando?  
> **Fran:** No creo que te enredes, pero los 3.500 vuelos son de las cuatro ciudades juntas, así que no sé cómo repartirlos. Podemos pedir cuántos pasajeros más hubo en cada ruta, o si no, sacar un promedio de kilómetros entre las cuatro.  
> **Cami:** Ya, así se ve mejor cuánto cambia, entre 17.500 y 52.500 toneladas. Pero no sé si 10 toneladas por vuelo es mucho o poco, ¿lo ponemos como dato a pedir junto con los kilómetros y los pasajeros de cada ruta?  
> **Fran:** Sí, pidámoslo, porque yo tampoco sé si 10 toneladas por vuelo es mucho o poco, y me cuesta imaginarme cuánto gasta un avión. ¿Armamos la respuesta con el rango de 17.500 a 52.500 toneladas y los datos que pedimos: CO2 por vuelo o por km, kilómetros y pasajeros de cada ruta, y cuán llenos van los aviones?  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B23 | 2/6 | 33 % |
| B56 | 1/6 | 17 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B12 | Pregunten: ¿cómo dirían la pregunta de la autoridad con sus propias palabras? ¿Qué han entendido hasta ahora por pasajero adicional? | Pídanles que subrayen en el enunciado lo que ya se sabe y que anoten aparte lo que falta para llegar a toneladas de CO2. | Pregunten: ¿es lo mismo un pasajero adicional que un vuelo adicional? ¿Qué datos necesitarían para pasar de personas a toneladas de CO2? | Recuerden que pueden pedir información adicional. Si dudan de cómo se cuenta a cada pasajero y del papel del tren, ofrezcan la tarjeta R3 de recursos a solicitud, sin sugerir cómo combinar los datos. |
| B23 | Pregunten primero: ¿qué han decidido hasta ahora y qué datos tienen o les faltan para armar el cálculo? Escuchen antes de sugerir nada. | Propongan que hagan un dibujo o esquema de la situación (ciudades, trayectos, pasajeros) y una lista de datos conocidos y desconocidos. | Pregunten: ¿de qué depende lo que emite una persona en un vuelo? ¿Cómo entraría eso dentro de su expresión y no solo como comentario? Si usan vuelos, ¿esos vuelos son de una ruta o de varias juntas? ¿Cómo los repartirían o promediarían? | Si necesitan saber cómo se reparten los pasajeros entre rutas, ofrezcan la tarjeta R2 de recursos a solicitud. Si dudan de qué se cuenta, ofrezcan la tarjeta R3. No escriban la expresión por ellos ni den valores de distancia o emisión. |
| B56 | Pregunten: ¿qué resultado tienen y cómo saben si es mucho o poco? ¿Qué han comparado hasta ahora? | Pídanles que escriban en una frase lo que dirían a la autoridad y que marquen qué parte de esa frase no han podido comprobar. | Pregunten: ¿podrían expresar su supuesto central por persona para imaginarlo mejor? ¿Qué referente externo les permitiría contrastar su cifra, y cuándo conviene pedirlo? | Cuando el grupo ya tenga su propia estimación y su rango, ofrezcan la tarjeta R4 de recursos a solicitud. Pídanles comparar el total y el valor por pasajero, y decidir cuál de sus supuestos explicaría la diferencia, sin decirles cuál es. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E3: muestra un cálculo con una emisión por vuelo inventada, donde la distancia se menciona pero no entra en la expresión. Sirve para anticipar el bloqueo B23 más frecuente y partir de una producción que muchos grupos reconocerán como propia.
2. Segundo E4: el grupo lista bien las fuentes de incertidumbre, pero no sabe si su supuesto central es razonable. Permite monitorear el bloqueo B56 y mostrar que listar incertidumbres no es validar.
3. Tercero E1: pasa de pasajeros por emisión por pasajero a una expresión con distancia y factor por pasajero-km, y revisa su propia distancia media y el promedio simple. Se selecciona para conectar con E3 (variable mencionada frente a variable dentro del modelo) y con E4.
4. Cuarto E2: construye la emisión desde vuelos extra, ocupación y combustible, y cuestiona si más pasajeros implican más vuelos. Se deja al final para secuenciar de menos a más supuestos encadenados y conectar con E1: ambas rutas llegan a un orden de magnitud parecido por caminos distintos.
5. Cierre: el docente no impone su propia ruta. Pide a un grupo real que diga a cuál escenario se parece su trabajo y por qué.

### Preguntas

- ¿Qué parte de su cálculo es un dato y cuál es un supuesto suyo? ¿Cómo lo dirían en el informe?
- ¿Qué pasaría con el resultado si cambia el factor por pasajero-km o la emisión por vuelo? ¿Qué supuesto pesa más?
- En E1, ¿qué supone un promedio simple de distancias sobre los pasajeros de cada ruta?
- En E2, ¿por qué dividir por los pasajeros por vuelo evita atribuir a una persona lo que emite todo el avión?
- ¿Es seguro que más pasajeros impliquen más vuelos si los aviones ya iban con asientos vacíos?
- ¿Qué cambia si cada pasajero es un viaje de ida o de ida y vuelta, y si se cuenta solo el vuelo o también el tren que se dejó de usar?
- ¿Cómo sabrían si una emisión por vuelo es mucha o poca sin un referente externo?

### Contraste con la evidencia independiente

Cada grupo fija primero su estimación y su rango, sin consultar nada. Después se entrega la tarjeta R4: la estimación publicada por Greenpeace (42.718 toneladas de CO2 equivalente), que no se usó para construir ningún modelo. Se compara con el total de cada escenario tal como aparece en sus transcripciones (E1: unas 31.900 toneladas; E2: unas 27.700 toneladas, con rango de 20.000 a 38.000; E3: 44.000; E4: de 17.500 a 52.500). Luego se compara el valor por pasajero, unos 80,4 kg, con el que se desprende del supuesto de cada grupo. Se pregunta qué supuesto explica la diferencia (distancia, factor por pasajero-km, ocupación, emisión por vuelo, ida y vuelta, bruto o neto) y se ajusta ese parámetro con una razón escrita. Se cierra con las limitaciones que irían en el informe para la autoridad.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** Variante hacia abajo (nivel P): úsela si, tras diagnosticar en P2-RM, el grupo no logra decidir supuestos ni estimar valores con varias rutas a la vez. Se trabaja una sola ruta, Sevilla-Madrid, con sus pasajeros adicionales entregados como tarjeta. El docente acuerda con el grupo un único supuesto de emisión por pasajero, y la validación se limita a comparar órdenes de magnitud con la estimación de la organización, sin análisis de rangos. Variante hacia arriba (nivel S2): úsela con grupos que ya llegaron a un resultado y un rango con facilidad, o en la segunda sesión para ampliar. Se pide además separar el efecto bruto del neto, descontando lo que habría emitido el tren, con un rango de valores plausibles para cada parámetro y una discusión de cuál supuesto pesa más en el resultado. Ninguna de las dos variantes es null. En ambas, las tarjetas siguen a solicitud y la estimación publicada solo se entrega en la validación.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad breve previa de estimación con datos incompletos, por ejemplo calcular un total multiplicando una cantidad por una tasa, donde cada grupo escriba y justifique sus supuestos y compare rangos con otros. Así se practica explicitar supuestos y expresar el cálculo con variables nombradas antes de abordar esta tarea. Esta tarea funciona mejor como parte de una secuencia de modelación (iniciación al ciclo completo con validación contra una referencia externa), más que como diagnóstico aislado, porque exige decidir supuestos, trabajar con rangos y comparar con una cifra publicada.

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
| Noticia | https://efeverde.com/greenpeace-la-crisis-del-tren-impulsa-los-viajes-en-avion-y-agrava-las-emisiones/ |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 24/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-22) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-22) |
| Commit | — |

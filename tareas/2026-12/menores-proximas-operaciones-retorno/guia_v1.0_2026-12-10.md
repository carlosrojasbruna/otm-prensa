# Guía docente · ¿Cuántos menores habrá en las próximas operaciones?

Tarea `2026-12-menores-proximas-operaciones-retorno` · guía versión 1 · 2026-12-10. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Cuántos menores habrá en las próximas operaciones? |
| Noticia | NPR, «Malaysia deports 1,450 Myanmar nationals, including children, despite safety fears», 2026-12-07, https://www.npr.org/2026/12/07/g-s1-157819/malaysia-deports-1-450-myanmar-nationals-including-children-despite-safety-fears |
| Nivel principal | U |
| Variantes | S |
| Contenidos | inferencia sobre proporciones; distribución binomial; intervalos de confianza; estimación bayesiana; sobredispersión y sesgo de muestreo |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 24/24 |
| Versión y fecha | v1 · 2026-12-10 |
| Cambios | rev. 2 de la guía: correcciones de texto de la revisión humana 2 (Carlos Rojas Bruna): nota de contexto en el lanzamiento, pregunta sobre si la operación del lunes es parte del plan de diciembre y rango aceptable para esa lectura. |

## 1. Meta de la clase (C1)

Se quiere observar cómo el grupo pasa de una única operación a una previsión con margen para el plan de diciembre, y si declara los supuestos que sostienen esa extrapolación (diciembre parecido al lunes, mar y aire iguales o distintos, posibles menores más pequeños no contados, dependencia entre personas del mismo depósito). También se observa si reconoce que repetir el conteo absoluto del lunes es un modelo inadecuado porque ignora el tamaño del plan y no da margen.

**Contenido.** Inferencia sobre proporciones: estimación de una proporción a partir de la operación del lunes, distribución binomial (o beta-binomial), intervalos de confianza o creíbles, intervalo predictivo para el número de menores, y sobredispersión y sesgo de muestreo al extrapolar desde una sola operación.

**Subcompetencias de modelación.**

- Comprender la situación: distinguir qué se observó (una operación, solo adolescentes) de qué se debe predecir (el plan de diciembre) y exigir un número con margen.
- Simplificar: decidir qué categorías cuentan como menores y si diciembre se parecerá al lunes, si mar y aire se tratan igual y qué hacer con posibles menores más pequeños no contados.
- Matematizar: definir el número de menores como variable aleatoria con una proporción desconocida y elegir la distribución (binomial o beta-binomial).
- Trabajar con el modelo: estimar la proporción, escalarla al total, construir un intervalo para la proporción y otro predictivo, y probar proporciones alternativas.
- Interpretar: traducir el intervalo a una cifra de planificación de personal.
- Validar: contrastar con el desglose de una operación posterior no usado para construir el modelo y discutir los sesgos de una sola operación.
- Comunicar: presentar la recomendación con su margen, supuestos y límites.

**Meta social.** Trabajo cooperativo en grupos pequeños que debaten y justifican oralmente cada supuesto antes de calcular, y que ejercen el papel de equipo asesor ante una organización de protección de la infancia.

**Evidencia que se recoge.**

- Reformulación escrita del problema (P1-MRS): qué se estima, para qué población y con qué datos.
- Lista de supuestos jerarquizados y registro de las preguntas hechas a la organización sobre R2, R3 y R4 (P2-RM).
- Definición explícita de la variable, de la proporción y de la distribución elegida (P3-MM).
- Cálculos con valor central, intervalo y tabla de sensibilidad con proporciones distintas para mar y aire (P4-WM).
- Recomendación con una cifra de planificación y su justificación en palabras (P5-INT).
- Contraste escrito entre la estimación y el desglose posterior, con revisión del modelo si queda fuera del intervalo (P6-VAL).
- Informe breve con valor esperado, intervalo, supuestos y límites, y exposición oral en la puesta en común (P7-EXP).

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Regla de tres con la proporción del lunes | S1 | Proporción 33/1.450 aplicada al total de 6.803. |
| R2 | Binomial con intervalo de confianza | S2 | El número de menores sigue una binomial con n = 6.803 y proporción estimada; intervalo de confianza para la proporción (Wald o Wilson) y rango predictivo. |
| R3 | Estimación bayesiana beta-binomial | U | Previa Beta sobre la proporción, actualización con 33 de 1.450 y distribución predictiva beta-binomial para diciembre. |
| R4 | Modelo con sobredispersión y estratos mar/aire | U | Beta-binomial con correlación intra-depósito y proporciones distintas para mar y aire; sensibilidad a la proporción en la parte aérea. |

### Modelo inadecuado (RX)

Repetir el conteo absoluto del lunes (33 adolescentes) como cifra para diciembre ignora que el plan de diciembre es unas 4,7 veces mayor que la operación del lunes; subestima la dotación necesaria y no entrega ningún margen de error.

### Solución de referencia

1) Menores identificados en la operación del lunes: 26 + 7 = 33, es decir una proporción de 33/1.450 ≈ 0,0228 (2,28 %). 2) Escalar al plan: 6.803 × 0,0228 ≈ 155 menores esperados. 3) Intervalo de confianza del 95 % para la proporción (Wilson): aproximadamente 1,6 % a 3,2 %, lo que da unos 110 a 216 menores. 4) Con la proporción fija, la binomial da una desviación de unos 12 menores (rango aproximado 131–179); el intervalo anterior, que incluye la incertidumbre de la proporción, es más amplio. 5) Enfoque bayesiano con previa uniforme: posterior Beta(34, 1.418), media ≈ 0,0234, esperado ≈ 159 menores. 6) Por sobredispersión (depósitos distintos) el intervalo real es más ancho, y los menores más pequeños no contados lo desplazan hacia arriba. 7) Sensibilidad: si la proporción de mar y de aire difiere, el total cambia de forma lineal en la proporción de aire, que pesa más (5.303 de 6.803). Resultado: Prever en torno a 155 menores (adolescentes) para el plan de diciembre, con un margen razonable entre unos 110 y unos 216; para planificar personal conviene considerar el extremo alto del rango y un margen adicional por menores más pequeños no contados y por la dispersión entre depósitos.

**Rango aceptable.** Valor central entre 150 y 160 menores; intervalo que debe cubrir al menos de 130 a 180 y puede llegar a unos 110–216 o más si el modelo incluye sobredispersión. También es aceptable un valor central cercano a 122 menores para las operaciones que faltan (intervalo de unos 87 a 170) si el grupo declara que la operación del lunes ya forma parte del plan de diciembre.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Bloqueo B12. Es probable que el grupo lea el enunciado como un cálculo directo con los números dados y no note que los datos describen solo una operación y solo a adolescentes, mientras que el plan de diciembre es mucho mayor. También puede pasar por alto que se piden un número y un margen, no una cifra exacta. |
| P2-RM | Bloqueo B23. Cuesta decidir qué se agrupa como menores y explicitar si diciembre se parecerá al lunes, si mar y aire se tratan igual y qué hacer con niños más pequeños no contados. Algunos grupos pueden adoptar el modelo inadecuado (repetir el conteo absoluto del lunes) sin declarar el supuesto implícito de que el volumen de diciembre no cambia las cifras. Otros pueden no pedir información adicional (R2, R3, R4) porque el enunciado parece completo. |
| P3-MM | Bloqueo B34. Pasar de «la proporción del lunes» a una variable aleatoria con proporción desconocida exige distinguir la proporción observada de la verdadera. Elegir entre binomial y beta-binomial supone decidir si las personas son independientes, y R3 dice que la composición puede cambiar entre depósitos sin ofrecer un desglose por depósito. |
| P4-WM | Bloqueo B45. Es probable confundir el intervalo para la proporción con el rango predictivo del número de menores, y tomar la variabilidad de la binomial con proporción fija como todo el margen de error. Una tabla de sensibilidad por mar y aire exige notar que la parte aérea pesa más en el total. |
| P5-INT | Bloqueo B56. Aun con un intervalo calculado, cuesta convertirlo en una cifra de dotación: decidir si se cubre el extremo alto, cuánto margen añadir por menores más pequeños no contados y por la dispersión entre depósitos, sin que el cálculo lo decida solo. Algunos grupos pueden quedarse con el valor central como si fuera una certeza. |
| P6-VAL | Bloqueo B67. La validación depende de un dato que no se usó para construir el modelo (R5) y que solo llega si se solicita. Es previsible que el grupo valide solo con la razonabilidad frente al tamaño del plan. Si el dato posterior cae fuera del intervalo, cuesta identificar cuál supuesto revisar: proporción constante, independencia o igualdad entre mar y aire. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1: lanzamiento y modelo) | 20 min de lanzamiento y 70 min de trabajo grupal | Leen el enunciado y los datos de partida (R1) y reformulan por escrito qué se estima y con qué datos. Después listan y jerarquizan supuestos, deciden qué solicitar (R2, R3, R4) y definen la variable, la proporción y la distribución elegida. | Presenta la situación sin aludir a la solución y aclara que pueden pedir información adicional. Nota de contexto: la noticia trata de personas deportadas, entre ellas adolescentes. El rol del grupo es ayudar a una organización que acompaña a esos menores; no se discute a las personas ni la medida. Considera que puede haber estudiantes migrantes, o con familiares en situaciones parecidas, y presenta el escenario con ese cuidado. Circula y diagnostica preguntando qué han hecho y qué supuesto están usando. No interviene aún con ayudas y no entrega la regla, el modelo ni el resultado. Entrega R2, R3 y R4 solo cuando las piden. |
| Comprensión y trabajo grupal (sesión 2: cálculo e interpretación) | 35 min | Estiman la proporción, escalan al total del plan, construyen el intervalo y el rango predictivo, y prueban proporciones alternativas para mar y aire. Redactan una recomendación con una cifra de planificación. | Circula y diagnostica preguntando qué representa cada resultado y qué supuesto lo sostiene. Anota qué rutas aparecen (R1 a R4) y qué bloqueos se observan para ordenar la puesta en común. Si un grupo está trabado, primero indaga qué ha intentado y solo después da la ayuda mínima, sin revelar el modelo ni el resultado. |
| Puesta en común | 20 min | Dos o tres grupos con rutas distintas exponen supuestos, modelo y recomendación. Comparan cómo trataron la diferencia entre el volumen del lunes y el del plan, y el margen de error. | Elige los grupos para mostrar la diversidad de rutas, incluido, si aparece, el modelo inadecuado de repetir el conteo del lunes. Pide que cada grupo justifique sus decisiones y que los demás las contrasten, sin declarar aún cuál es correcta. |
| Validación y cierre | 35 min | Solicitan el contraste con una operación posterior (R5) y comparan el desglose con su intervalo. Revisan supuestos si queda fuera, discuten los sesgos de basarse en una sola operación y redactan el informe breve con valor esperado, intervalo, supuestos y límites. | Entrega el desglose posterior solo cuando lo piden, según lo decidido antes de la clase (ver uso_variantes). Guía el cierre con preguntas sobre qué supuesto revisar y qué advertencias incluir, y no entrega la solución de referencia. |

**Agrupamiento.** Grupos de tres o cuatro estudiantes que trabajan las dos sesiones juntos, para que haya discusión de supuestos y verbalización de las decisiones antes de calcular.

**Roles.** Cada grupo rota entre portavoz (comunica decisiones y preguntas al docente y a la organización), registrador (anota supuestos, definiciones y cálculos) y escéptico (cuestiona cada supuesto y pregunta qué pasaría si fuera falso). Los roles se mantienen por fase y rotan al cambiar de sesión.

**Producciones que se registran.**

- Reformulación escrita del problema.
- Lista de supuestos jerarquizados con las preguntas hechas a la organización.
- Definición de la variable, de la proporción y de la distribución elegida.
- Hoja de cálculos con valor central, intervalo, rango predictivo y tabla de sensibilidad para mar y aire.
- Recomendación con la cifra de planificación y su justificación.
- Contraste escrito con el desglose posterior.
- Informe breve con valor esperado, intervalo, supuestos y límites, y exposición oral.

**Tecnología.** Se permite calculadora, planilla o software estadístico solo en P4-WM (calcular proporciones, intervalos y la tabla de sensibilidad, o simular el número de menores) y para elaborar el informe en P7-EXP. No se usa para decidir qué se agrupa como menores, qué supuestos adoptar, qué distribución elegir ni cómo interpretar el intervalo: esas decisiones de P2-RM, P3-MM, P5-INT y P6-VAL quedan en manos del grupo.

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · ruta esperada

| Campo | Valor |
|---|---|
| Corridas | N4_AA_r1 |
| Perfil del grupo | Tramo U (universitario), nivel N4, estilo AA. |
| Ruta observada | P4-WM → P6-VAL → P5-INT → P6-VAL → P7-EXP |
| Supuestos que emergieron | proporción del lunes (2,3 %) aplicable a diciembre; misma tasa de menores por aire que por mar; muestra aleatoria e independiente (para el IC, luego cuestionada); dependencia por conglomerados (14 depósitos) que ensancha el margen; menores = adolescentes del desglose; posibles menores de 12 no contados; total de diciembre = 6.803 |
| Modelo al que llegaron | binomial |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo construye el intervalo binomial y enseguida revisa su supuesto de independencia: los 14 depósitos funcionan como conglomerados, por eso el intervalo sirve de piso y no de techo. También declara que el valor central depende de suponer la misma tasa por aire y que los menores más pequeños podrían no estar contados. Al compararlo con los otros escenarios, el curso ve que validar no es solo calcular un margen, sino preguntarse qué supuestos lo sostienen y pedir los datos que lo pondrían a prueba (por depósito, por vía y la definición de menor).

**Extracto de diálogo simulado.**

> **Fran:** Con IC al 95%: EE = √(p(1−p)/n) = √(0,0228·0,977/1450) ≈ 0,0039, así que p = 0,0228 ± 1,96·0,0039 ≈ 0,015 a 0,030, o sea entre 103 y 207 menores en 6.803. Pero eso supone muestra aleatoria e independiente, y acá no: vienen de 14 depósitos y por mar, así que el margen real debería ser mayor.  
> **Cami:** Cierto, el IC binomial sirve de piso, no de techo, porque hay conglomerados: 14 depósitos, y los niños pueden concentrarse en unos pocos. Además, ¿te fijaste que "todos ellos adolescentes" puede dejar fuera a menores de 12 años? Habría que pedir la distribución por depósito y los datos de operaciones aéreas.  

### E2 · estratos con proporciones supuestas

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1 |
| Perfil del grupo | Tramo U (universitario), nivel N2, estilo VV. |
| Ruta observada | P1-MRS → P4-WM → P6-VAL → P4-WM → P2-RM → P5-INT → P7-EXP |
| Supuestos que emergieron | proporción por mar igual a la del lunes (≈2,3%); proporción por aire posiblemente distinta (más familias); proporción aérea entre 2% y 6% (4% y 6% inventados); volumen de diciembre según el plan: 1.500 por mar y 5.303 por aire; una sola operación da confianza baja |
| Modelo al que llegaron | proporcional por estratos |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Este grupo separa mar y aire y explora proporciones aéreas distintas, pero sin un modelo de la variabilidad de muestreo: el rango sale solo de porcentajes elegidos por ellos. Frente a E1, el curso distingue entre un margen que surge de un modelo probabilístico y uno que surge de escenarios de sensibilidad, y valora que el grupo declare por escrito qué proporciones son inventadas y no datos. Sirve para discutir que la parte aérea pesa más en el total y que esa es la mayor fuente de incertidumbre.

**Extracto de diálogo simulado.**

> **Cami:** Buena, pidamos datos de otras operaciones, y mientras tanto armemos un rango: por mar 1.500 × 0,023 ≈ 34 menores, y por aire probamos con 2%, 4% y 6% de 5.303 (≈ 106, 212, 318). ¿Te parece o me estoy pasando con los porcentajes?  
> **Fran:** No te pasas, me gusta el rango, pero ¿de dónde sacamos el 4% y el 6%? Si los inventamos, mejor lo anotamos como suposición: [dibujo: dos barras, mar con 34 y aire con 106 a 318], o sea entre 140 y 352 en total.  
> **Cami:** Sí, el 4% y el 6% me los inventé para ver cómo cambiaba el total, así que los anotamos como suposición. Pidamos el porcentaje real de menores en otras operaciones por aire, para cambiarlos por datos.  

### E3 · bloqueo en matematizar

| Campo | Valor |
|---|---|
| Corridas | N1_AA_r1 |
| Perfil del grupo | Tramo U (universitario), nivel N1, estilo AA. |
| Ruta observada | P3-MM → P4-WM → P3-MM → P4-WM → P5-INT → P7-EXP |
| Supuestos que emergieron | la proporción de menores del lunes (2,28 %) se aplica a todo diciembre; mar y aire con la misma proporción de menores (por falta de datos del aire); el lunes como muestra al azar; los 14 depósitos podrían ser distintos entre sí (el margen se quedaría corto); total de diciembre de 6.803 personas |
| Modelo al que llegaron | proporcional con intervalo binomial |
| Dónde se trabaron y cómo se destrabaron | B23: Se resolvió entre pares (peer). En los turnos 3 y 4 el grupo tiene el valor central pero no sabe qué fórmula usar para el margen de error; Fran propone pedir datos de otras operaciones para armar un rango y, a partir de esa idea, Cami sugiere en el turno siguiente la fórmula del intervalo para una proporción, que Fran calcula paso a paso declarando que supone que el lunes fue una muestra al azar. |

**Qué aprende el curso.** El grupo llega rápido a la regla de tres, pero se traba al convertir la pregunta por el margen en un modelo: no sabe qué fórmula corresponde. Al destrabarse elige el intervalo para una proporción y nombra el supuesto de muestra al azar que lo sostiene. Comparado con E1, el curso ve que el mismo intervalo puede quedar como resultado final o ser puesto en duda por la estructura de depósitos; y comparado con E2, que el margen puede venir de un modelo de muestreo o de escenarios.

**Extracto de diálogo simulado.**

> **Cami:** Mmm, tienes razón, pero no tenemos datos del aire, ¿no? Entonces podríamos usar el 2,28% igual: 0,0228 × 6.803 ≈ 155 menores, aunque no sé qué margen de error ponerle.  
> **Fran:** Sí, 0,0228 × 6.803 = 155,1, me da lo mismo. Para el margen de error no sé qué fórmula usar, ¿y si pedimos el porcentaje de menores en otras operaciones, para ver cuánto varía y armar un rango?  
> **Cami:** Buena idea, pidamos eso, y también cuántos menores iban en las operaciones por aire. Mientras tanto, ¿podríamos sacar un margen con la fórmula de proporción, algo como p ± 1,96·√(p(1−p)/n), con p = 0,0228 y n = 1450?  

### E4 · validar antes de extrapolar

| Campo | Valor |
|---|---|
| Corridas | N3_AA_r1 |
| Perfil del grupo | Tramo U (universitario), nivel N3, estilo AA. |
| Ruta observada | P4-WM → P6-VAL → P2-RM → P5-INT → P6-VAL → P7-EXP |
| Supuestos que emergieron | diciembre se parece al lunes (proporción constante); personas independientes entre sí (para el error estándar); la proporción del lunes solo vale para el tramo por mar; escenario: el aire se parece al mar (para obtener 155) |
| Modelo al que llegaron | binomial (intervalo de wald) |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Tras validar, el grupo restringe el alcance del modelo: aplica la proporción del lunes solo al tramo por mar y deja la parte aérea sin estimar, presentando el total solo como un escenario condicionado. Además corrige a tiempo que su margen es un mínimo porque no incluye el efecto de los depósitos. Frente a E1 y E2, el curso discute la tensión entre negarse a extrapolar y entregar una cifra útil para contratar personal.

**Extracto de diálogo simulado.**

> **Cami:** Entonces por mar serían unos 34 ± 12 (más ancho por el efecto de los depósitos), y por aire no podemos estimar nada hasta tener datos; 155 solo sería un escenario si el aire se parece al mar. ¿Entregamos eso, pidiendo menores por depósito y datos de operaciones aéreas?  
> **Fran:** Ojo, Cami: ±12 sale de 1.500·0,0039·1,96 ≈ 11,5, o sea es el margen sin corregir por depósitos, así que el real sería más ancho y sin datos por depósito no sé cuánto. Entreguemos así: por mar ~34 con margen mínimo ±12, por aire sin estimar, y pedimos datos por depósito y de otras operaciones.  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B23 | 1/6 | 17 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B23 | Antes de ayudar, pregunten: «¿Qué han hecho hasta ahora y qué número tienen?». Reconozcan que ya tienen un valor central a partir del desglose del lunes y pregunten qué les falta para responder la parte del margen de error. | Pídanles que escriban en una línea qué quieren estimar (el número de menores de diciembre) y qué en su cálculo podría cambiar si diciembre fuera otra operación distinta. Sugieran un dibujo con la operación del lunes y el plan de diciembre, separando mar y aire. | Pregunten: «Si diciembre fuera otra operación con las mismas características, ¿el número de menores saldría exactamente igual? ¿Qué cantidad es conocida y cuál desconocida? ¿Qué supuesto sobre cómo se eligió a las personas necesitan para dar un margen?». Así, como en E3, el grupo pasa de la regla de tres a pensar en un modelo de muestreo sin que el docente nombre la fórmula. | Ofrezcan el recurso R3 (las personas salieron de varios depósitos y la composición puede cambiar de uno a otro) y el R4 (el tipo de traslado podría relacionarse con quiénes son trasladados). Pídanles que decidan qué supuestos simplificadores aceptan y que busquen en sus apuntes un modelo para contar casos de «menor o no menor» y un procedimiento de intervalo que les sirva, justificando la elección. No escriban la fórmula ni el resultado. |
| B12 | Pregunten: «¿Cómo entendieron lo que se pide? ¿Qué datos tienen y de qué población hablan?». Escuchen antes de orientar. | Pidan que reformulen el problema con sus palabras: qué se estima, para qué población y con qué datos. Sugieran una tabla de dos columnas: lo que describe el desglose del lunes y lo que se planea para diciembre. | Pregunten: «¿A quiénes describe el desglose y a cuántas personas? ¿Y el plan de diciembre? ¿La organización necesita una cifra exacta o algo distinto?». Orienten hacia notar la diferencia de tamaño y de población sin dar el modelo. | Pidan que relean el enunciado y comparen el tamaño de la operación del lunes con el plan de diciembre (por mar y por aire), y que digan qué consecuencia tiene eso para usar el número del lunes tal cual. No les den la cifra de diciembre ni el método. |
| B34 | Pregunten: «¿Qué han escrito y qué cantidad han dejado fija?». Reconozcan lo avanzado en la simplificación y pidan que expliquen qué supuestos están usando. | Sugieran que escriban con una frase qué cantidad es la desconocida y qué cantidad es la que puede variar de una operación a otra. Un diagrama de personas que «son menores» o «no lo son» puede ayudar. | Pregunten: «¿Qué tipo de cantidad es el número de menores entre un total de personas? ¿Es lo mismo la proporción que el número? ¿Qué distribución conocen para contar casos de ese tipo?». No nombren la distribución. | Si siguen trabados, ofrezcan el recurso R3 (varios depósitos, sin desglose por depósito) y pidan que definan por escrito la variable, la proporción y la distribución que elijan, y qué supuesto de independencia hacen. Que decidan ellos; el docente no entrega el modelo. |
| B45 | Pregunten: «¿Qué cálculo han hecho y qué les dice?». Pidan que lean en voz alta qué es cada número de su procedimiento. | Sugieran que ordenen su trabajo en pasos: estimar la proporción, llevarla al total de diciembre, dar un margen y probar otras proporciones. Una tabla con lo que cambia en cada caso ayuda. | Pregunten: «¿Qué parte de su resultado cambia si la proporción por aire no fuera la del mar? ¿Cuál de los dos tramos pesa más en el total de diciembre? ¿El margen que calcularon incluye todas las fuentes de incertidumbre?». | Pidan que prueben varias proporciones alternativas para la parte aérea, anotadas claramente como supuestos y no como datos (como hizo el grupo de E2), y que registren el total en cada caso. Pueden pedir el recurso R4 sobre el tipo de traslado. No les indiquen qué proporciones usar ni el total. |
| B56 | Pregunten: «¿Qué cifra tienen y qué le dirían a la organización?». Escuchen si hablan solo del valor central o también del margen. | Sugieran que se pongan en el lugar de quien contrata personal y escriban en palabras qué pasaría si falta personal y qué pasaría si sobra. | Pregunten: «¿Por qué recomendarían esa cifra y no el valor central? ¿Cubrirían el extremo alto del rango? ¿Qué harían con la incertidumbre sobre menores más pequeños no contados?». | Ofrezcan el recurso R2 (el desglose solo identifica adolescentes; no se sabe si hubo menores más pequeños no contados) y pidan que decidan cómo cambia su recomendación y que la justifiquen en palabras. No les digan qué cifra planificar. |
| B67 | Pregunten: «¿Con qué han comparado su estimación hasta ahora y qué los hace confiar o dudar?». | Sugieran que escriban de antemano qué resultado observado los haría dudar de su modelo y qué supuestos revisarían primero. | Pregunten: «¿Qué dato tienen que no hayan usado para construir el modelo? ¿Qué sesgos puede tener basarse en una sola operación? ¿Es el mismo intervalo si las personas no son independientes entre sí?». | Ofrezcan el recurso R5 (desglose de una operación posterior de diciembre) y pidan que comparen el número observado de adolescentes, escalado al tamaño de esa operación, con su intervalo. Si queda fuera, que revisen sus supuestos de proporción constante, independencia e igualdad entre mar y aire. No entreguen el intervalo ni la conclusión. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E3 (estimación proporcional con intervalo binomial tras el bloqueo en matematizar). Razón: es la ruta más cercana a lo que muchos grupos harán y permite monitorear cómo pasaron del valor central a un margen; se anticipa el bloqueo B23 y no se parte por la ruta del docente.
2. Segundo E2 (estratos mar/aire con proporciones supuestas). Razón: seleccionar una solución cuyo margen viene de escenarios y no de un modelo de muestreo, para que el curso distinga ambos orígenes del rango y vea que la parte aérea pesa más en el total.
3. Tercero E1 (binomial con revisión del supuesto de independencia y los 14 depósitos). Razón: secuenciar desde lo simple a lo que cuestiona el intervalo; conecta con E3 mostrando que el mismo intervalo puede ser un piso y no un techo.
4. Cuarto E4 (validar antes de extrapolar, restringiendo el alcance al tramo por mar). Razón: conectar todas las soluciones con la tensión entre negarse a extrapolar y entregar una cifra útil para contratar personal; cierra con la validación como criterio de comparación.

### Preguntas

- ¿Qué supuestos necesita cada grupo para pasar del lunes a diciembre y cuáles son datos y cuáles son decisiones suyas?
- ¿La operación del lunes es parte del plan de diciembre o se suma a él? El enunciado no lo aclara: el plan trae 1.500 personas por mar y la operación del lunes fue de 1.450, también por mar. Si ya está incluida, quedan unas 5.353 personas, casi todas por aire, y la misma proporción da unos 122 menores en lo que falta (con los 33 ya observados, los 155 del mes). Pida que cada grupo declare cuál de las dos lecturas usó.
- En E2, ¿qué proporciones aéreas fueron elegidas por los estudiantes y no medidas? ¿Cómo cambia el total según ellas?
- En E1 y E3, ¿por qué el intervalo para una proporción puede quedarse corto cuando las personas vienen de 14 depósitos?
- ¿Es lo mismo un margen que viene de un modelo de muestreo que uno que viene de probar escenarios? ¿Cuál convence más y por qué?
- ¿Qué pasa con los menores más pequeños que el desglose no cuenta aparte? ¿Hacia dónde mueve eso la cifra de planificación?
- En E4, ¿es razonable dejar sin estimar la parte aérea? ¿Qué le entregarían a la organización que debe contratar personal?
- ¿Por qué repetir el conteo absoluto del lunes como cifra para diciembre (modelo RX) no sirve aunque sea un dato real?
- ¿Qué modelo es más eficiente para la decisión de la organización y cuál es el costo de equivocarse por defecto o por exceso?

### Contraste con la evidencia independiente

Usar la evidencia independiente descrita en la tarea: el desglose por sexo y edad de una operación posterior de diciembre (recurso R5), que no se utilizó para construir ningún modelo. Pidan a cada grupo que compare el número observado de adolescentes, escalado al tamaño de esa operación, con el intervalo que había predicho. Si cae dentro, discutan qué tan estrecho o ancho era el intervalo; si cae fuera, revisen los supuestos de proporción constante, de independencia entre personas y de igualdad entre mar y aire. Comparen cuáles de los escenarios E1 a E4 habrían resistido mejor y qué datos adicionales habrían mejorado la estimación. Mientras no se publique ese desglose, dejen la validación como un contraste pendiente y no inventen datos.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** Variante hacia abajo (S): conviene usarla si el grupo no maneja binomial ni intervalos de confianza, o si al circular se ve que la mayoría queda trabada en B34 o B45. Cambia así: se pide una sola estimación puntual del número de menores esperados, con un supuesto acordado en el grupo (diciembre se parecerá al lunes) y sin intervalos formales; la validación consiste en discutir si la cifra es razonable frente al tamaño del plan y en dar un rango intuitivo. Variante hacia arriba: no existe en esta tarea (es null), de modo que para grupos que avanzan rápido no hay una versión más exigente diseñada; se les puede pedir, dentro de la tarea misma, trabajar la ruta con sobredispersión y estratos mar/aire (R4) y sustentar la sensibilidad a la parte aérea del plan. Antes de la clase, el docente debe decidir cómo ofrecer R5: la tarea declara que ese desglose posterior existe como supuesto del escenario, pero no trae los datos. Debe prepararlos y declararlos como ficticios, o bien sustituir el contraste por una discusión sobre qué resultado contradiría el intervalo.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa breve, sin esta noticia, en la que estimen una proporción a partir de un conteo pequeño y justifiquen oralmente qué supuestos permiten extrapolar a un total mayor y cuánto confiarían en el resultado. Ayuda a instalar la idea de que se pide un número con margen y no una cifra exacta. Con este grupo, además, la tarea funciona mejor como iniciación en su variante hacia abajo (S). La versión de nivel U es parte de una secuencia sobre inferencia sobre proporciones, binomial e intervalos, y supone que esos contenidos ya fueron vistos; no sirve como diagnóstico inicial.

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
| Noticia | https://www.npr.org/2026/12/07/g-s1-157819/malaysia-deports-1-450-myanmar-nationals-including-children-despite-safety-fears |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 24/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-10) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-10) |
| Commit | — |

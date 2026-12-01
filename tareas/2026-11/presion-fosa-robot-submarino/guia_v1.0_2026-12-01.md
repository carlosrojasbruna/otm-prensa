# Guía docente · ¿Qué presión tendría que aguantar un robot que llegue al fondo de la fosa?

Tarea `2026-11-presion-fosa-robot-submarino` · guía versión 1 · 2026-12-01. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Qué presión tendría que aguantar un robot que llegue al fondo de la fosa? |
| Noticia | Deutsche Welle (español), «Un robot baja a 6.000 metros y halla erupciones explosivas que la ciencia daba por imposibles», 2026-11-27, https://www.dw.com/es/un-robot-baja-a-6-000-metros-y-halla-erupciones-explosivas-que-la-ciencia-daba-por-imposibles/a-80080956?maca=spa-rss-sp-cyt-1012-rdf |
| Nivel principal | U |
| Variantes | S |
| Contenidos | modelos dinámicos continuos (ecuaciones diferenciales simples); análisis de sensibilidad; estimación y órdenes de magnitud; crítica y comparación de modelos |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 24/24 |
| Versión y fecha | v1 · 2026-12-01 |
| Cambios | rev. 2 de la guía: correcciones de texto de la revisión humana 2 (Carlos Rojas Bruna): rango de presión del fondo, el valor de 592 atm como cifra informada y no medición, modelo inadecuado, intervenciones B56 y B67, variantes y contraste de validación |

## 1. Meta de la clase (C1)

Cómo el grupo pasa de una noticia sobre un robot submarino a una recomendación para un vehículo que llegue al fondo de la fosa: si distingue profundidad de presión, declara qué supone sobre el agua y la atmósfera, entrega un rango y no un solo número, y contrasta su modelo con la cifra informada para unos 6.100 metros.

**Contenido.** Modelos dinámicos continuos (ecuaciones diferenciales simples) para la presión en función de la profundidad, análisis de sensibilidad, estimación y órdenes de magnitud, y crítica y comparación de modelos.

**Subcompetencias de modelación.**

- Comprender la situación y reformular qué magnitud falta estimar y qué se compara (P1-MRS)
- Simplificar: decidir y justificar supuestos sobre densidad, presión en superficie, gravedad y margen de seguridad (P2-RM)
- Matematizar: expresar la presión como función de la profundidad y fijar unidades (P3-MM)
- Trabajar con el modelo y barrer parámetros inciertos para obtener un rango (P4-WM)
- Interpretar el cálculo como una presión de diseño con margen, en el contexto del vehículo (P5-INT)
- Validar contrastando con la medición informada y criticar el origen de esa cifra (P6-VAL)
- Comunicar la recomendación diciendo qué no se sabe y qué datos mejorarían la estimación (P7-EXP)

**Meta social.** Trabajo cooperativo en grupos que deben acordar supuestos y defender una recomendación ante un interlocutor que decide, el equipo de ingeniería. Se busca que verbalicen y justifiquen sus decisiones entre pares.

**Evidencia que se recoge.**

- Reformulación escrita del problema (P1-MRS)
- Lista escrita de supuestos con justificación y registro de si pidieron R2 y cómo la usaron (P2-RM)
- Ecuación o gráfico de presión versus profundidad con parámetros nombrados (P3-MM)
- Tabla o gráfico con valores en el límite del robot y en el fondo, y un rango (P4-WM)
- Frase de recomendación con valor, rango y margen elegido (P5-INT)
- Comparación numérica entre predicción y valor informado, con explicación de la discrepancia y modificación del modelo si corresponde (P6-VAL)
- Informe o exposición con el modelo elegido, el rango y sus límites (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Regla empírica de una atmósfera por cada diez metros | S1 | p ≈ 1 + h/10 con h en metros; comparación por razón entre dos profundidades. |
| R2 | Presión hidrostática con densidad constante | S2 | p = p0 + ρ·g·h con ρ estimado por el grupo; análisis con dos o tres valores de ρ. |
| R3 | Ecuación diferencial con compresibilidad del agua | U | dp/dz = ρ0·(1 + β·p)·g con solución exponencial; comparación con el modelo de densidad constante. |
| R4 | Sensibilidad y presión de diseño | U | Barrido de ρ, β, g y margen de seguridad; propagación del rango al valor de diseño y comparación con el valor informado por Live Science. |

### Modelo inadecuado (R5)

Concluir que, como el robot llega a poco más de la mitad de la profundidad del fondo de la fosa, basta un vehículo unas 1,7 veces más resistente, y fijar la exigencia por la razón de profundidades sin calcular presión ni margen. Falla porque el criterio de diseño es un umbral de resistencia estructural en atmósferas, no una proporción de profundidad, y no incluye la presión atmosférica, el margen de seguridad ni el efecto de la densidad.

### Solución de referencia

1) Modelo de presión hidrostática: dp/dz = ρ(p)·g con p(0) = 1 atm. 2) Versión simple con densidad constante ρ = 1.025 kg/m³: p = 1 + ρ·g·h/101.325 atm; en 6.500 m resulta unas 646 atm y en 11.000 m unas 1.093 atm. 3) Versión con compresibilidad: ρ = ρ0·(1 + β·p) con β cercano a 4,5·10⁻¹⁰ Pa⁻¹, que da p = (e^(β·ρ0·g·z) − 1)/β; en 6.500 m unas 656 atm y en 11.000 m unas 1.122 atm. 4) Razón fondo/límite del robot: cerca de 1,7 veces. 5) Sensibilidad: variar ρ entre 1.000 y 1.050 kg/m³ y β entre cero y su valor típico mueve la presión del fondo entre unas 1.065 y 1.150 atm. 6) Margen de seguridad (por ejemplo 25 a 40 %) para fijar la presión de diseño. 7) Contraste con el valor informado por Live Science: con ρ = 1.000 kg/m³ el modelo da unas 592 atm en 6.100 m, igual al valor informado; con agua de mar da unas 606 a 615 atm. La noticia no dice cómo se obtuvo esa cifra: la diferencia de 2 a 4 % puede venir de la densidad que supone la fuente o de redondeos. Resultado: La presión en el fondo de la fosa es del orden de 1.100 atmósferas (rango razonable 1.065 a 1.150), cerca de 1,7 veces la que soporta el robot actual en su límite (unas 650 atm); con margen de seguridad el vehículo debería diseñarse para unas 1.400 a 1.600 atmósferas.

**Rango aceptable.** Presión en el fondo entre 1.060 y 1.150 atm; razón fondo/límite entre 1,6 y 1,75; presión de diseño con margen entre 1.300 y 1.700 atm según el margen elegido. Cualquier respuesta que explicite supuestos y muestre sensibilidad es defendible.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | B12: lo esperable es quedarse con las profundidades del enunciado y no ver que lo que condiciona al vehículo es la presión. También puede costar reconocer que se pide una comparación entre el fondo de la fosa y el límite del robot actual, además de un valor absoluto. |
| P2-RM | B23: hay muchas decisiones abiertas a la vez (densidad constante o variable, si se suma la presión en la superficie, qué gravedad usar, qué margen pedir) y algunos grupos pueden saltarlas sin declararlas. El margen de seguridad no sale de ningún dato y puede parecer arbitrario. Quizá no pidan R2 por no darse cuenta de que la densidad es una decisión suya. |
| P3-MM | B34: pasar de las decisiones tomadas a una relación explícita entre presión y profundidad. Quien incorpore que la densidad cambia hacia el fondo debe plantear una relación diferencial, algo exigente aun a nivel universitario. También hay riesgo de mezclar unidades (pascales y atmósferas) o de dejar parámetros sin nombre. |
| P4-WM | B45: calcular con un solo conjunto de valores y presentar un solo número, sin barrer los parámetros inciertos. Quienes eligen el modelo con ecuación diferencial pueden quedarse atascados en resolverlo o en comparar con el modelo más simple. |
| P5-INT | B56: traducir el cálculo a una presión de diseño. Es esperable que algunos grupos fijen la exigencia por la razón entre las profundidades (el modelo inadecuado R5) sin calcular presión, sin sumar la presión de la superficie y sin margen. Cuesta justificar el margen en un contexto donde R3 dice que se decide caso a caso. |
| P6-VAL | B56: al recibir R4, un grupo puede ajustar parámetros hasta hacer coincidir su resultado con la cifra informada sin preguntarse de dónde viene esa cifra ni qué densidad supone. También puede tratarla como verdad indiscutible o descartarla sin argumento. |
| P7-EXP | B67: presentar el resultado como cifra única y segura. Cuesta decir con claridad qué no se sabe, qué supuestos pesan más en el rango y qué datos mejorarían la estimación, y relacionarlo con la decisión del equipo de ingeniería. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1) | 80 min | Leen el enunciado y reformulan con sus palabras qué se pide y qué se compara. Listan supuestos y deciden qué información pedir (R2). Proponen una relación entre presión y profundidad y empiezan a calcular. Registran por escrito cada decisión. | Presenta la situación sin resolver nada y aclara solo vocabulario. Circula, escucha y diagnostica con preguntas como «¿qué han hecho hasta ahora?» y «¿qué magnitud están calculando?». Entrega R2 solo si el grupo la solicita. No interviene aún en las decisiones de modelación. |
| Puesta en común (sesión 1) | 10 min | Cada grupo muestra brevemente sus supuestos y el tipo de modelo elegido. Los demás comparan sin que se declare cuál es correcto. | Modera, hace visible la diversidad de supuestos y modelos y no valida ni corrige resultados. Anota los bloqueos que observó en los grupos. |
| Comprensión y trabajo grupal (sesión 2) | 35 min | Retoman su modelo, calculan en el límite del robot y en el fondo, barren los parámetros inciertos y obtienen un rango. Formulan una presión de diseño con margen y la expresan en el contexto del vehículo. | Circula y diagnostica según el bloqueo observado, con la ayuda mínima primero (una pregunta sobre lo ya hecho). Si algún grupo cierra con una razón de profundidades, pregunta qué magnitud estructural debe resistir el vehículo, sin dar el modelo. Entrega R3 solo si lo piden. |
| Puesta en común (sesión 2) | 15 min | Comparan rangos y presiones de diseño entre grupos y discuten qué supuestos explican las diferencias. | Organiza la comparación y pregunta qué supuesto mueve más el resultado. No anuncia la solución de referencia. |
| Validación y cierre | 40 min | Solicitan R4 y contrastan su predicción para unos 6.100 metros con el valor informado. Discuten la diferencia, de dónde pudo salir esa cifra y si corresponde modificar el modelo. Cada grupo defiende su recomendación ante el equipo de ingeniería (el docente y el resto), diciendo qué no se sabe y qué datos ayudarían. | Entrega R4 solo después de que cada grupo tenga su rango. Pregunta qué supone la cifra informada y qué cambiaría en el modelo. Cierra con los criterios de una buena justificación (supuestos explícitos, rango, límites) y no con una cifra única. |

**Agrupamiento.** Grupos pequeños de modo que todos puedan hablar y decidir. Se mantienen los mismos grupos en ambas sesiones para conservar sus registros de supuestos y modelos.

**Roles.** Rotativos y acordados por el grupo: quien registra supuestos y decisiones, quien calcula y construye la tabla o el gráfico, y quien vela por que se justifique cada decisión y se declaren las unidades. En la defensa, el portavoz explica el modelo y otro integrante responde sobre los límites.

**Producciones que se registran.**

- Reformulación escrita del problema
- Hoja de supuestos con justificación
- Ecuación o gráfico de presión versus profundidad con parámetros nombrados
- Tabla o gráfico con valores y rango
- Frase de recomendación con valor, rango y margen
- Comparación entre predicción y valor informado con explicación de la discrepancia
- Informe o exposición final con el modelo elegido, el rango y sus límites

**Tecnología.** Se permite calculadora, hoja de cálculo o graficador para el trabajo de P4-WM (calcular, barrer parámetros, graficar) y para la comparación de P6-VAL. Un programa de cálculo simbólico o numérico puede usarse para resolver una ecuación diferencial solo después de que el grupo la haya planteado por su cuenta. No se usa tecnología para decidir supuestos ni para elegir el modelo (P2-RM y P3-MM).

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · corrección por compresibilidad

| Campo | Valor |
|---|---|
| Corridas | N4_AA_r1 |
| Perfil del grupo | Tramo U, nivel N4, estilo AA. |
| Ruta observada | P3-MM → P4-WM → P6-VAL → P5-INT → P7-EXP |
| Supuestos que emergieron | presión atmosférica en superficie sumada a la del agua; densidad del agua de mar de 1025 kg/m³ en el modelo base; gravedad de 9,8 m/s² (con leve variación ignorada); densidad aumenta con la presión según un módulo de compresibilidad de 2,2 GPa; densidad promedio corregida en un 2,5 %; incertidumbre de ±3-5 % por K variable, temperatura, salinidad y profundidad aproximada |
| Modelo al que llegaron | hidrostático lineal con corrección por compresibilidad |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Es la corrida más cercana a la ruta de compresibilidad y sensibilidad (R3–R4): parte del modelo de densidad constante, suma la atmósfera y luego estima cuánto se queda corto por la compresión del agua, sin resolver la ecuación diferencial sino con una densidad promedio corregida. Al compararla con E2 y E3, el curso ve que la compresibilidad pasa de comentario cualitativo a supuesto cuantificado, y que la incertidumbre se declara por fuentes. También muestra lo que aún falta: la recomendación queda condicionada a más datos, pero no se fija margen de seguridad ni presión de diseño, que es justamente lo que pide el equipo de ingeniería.

**Extracto de diálogo simulado.**

> **Fran:** Usemos el módulo de 2,2 GPa: a 11.000 m, P/K ≈ 1,1·10⁸/2,2·10⁹ ≈ 0,05, así que ρ sube ~5% al fondo y ~2,5% en promedio. Entonces P ≈ 1,13·10⁸ Pa, y después pedimos el perfil real para contrastar.  
> **Cami:** Con la corrección, a 6.500 m da ≈ 6,6·10⁷ Pa y el cociente sigue en ≈ 1,7. La incertidumbre sería de unos pocos %, porque K sube con la presión y además faltan temperatura, salinidad y el valor exacto de "unos 11.000".  
> **Fran:** Estoy de acuerdo: unos 1,13·10⁸ Pa (≈1.120 atm) con ±3-5 %, o sea 1,7 veces lo que aguanta el robot. Pero para recomendar hay que pedir más datos: un solo hallazgo a 6.148 m no prueba que haya depósitos más abajo, y tampoco sabemos el costo ni qué tan difícil es construir el vehículo, ¿lo ponemos en la respuesta?  

### E2 · regla de una atmósfera cada diez metros

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1 |
| Perfil del grupo | Tramo U, nivel N2, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P4-WM → P6-VAL → P7-EXP |
| Supuestos que emergieron | presión aumenta parejo con la profundidad (1 atm cada 10 m); se suma 1 atm de la superficie; el agua del fondo está más comprimida y pesa más (efecto cualitativo); la profundidad de 11.000 m es aproximada |
| Modelo al que llegaron | lineal |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo trabaja con la regla empírica (ruta R1) sin escribir densidad ni gravedad, pero sí decide sumar la atmósfera de superficie. Al contrastarlo con E1 y E3, el curso ve que la regla llega a una respuesta del mismo orden, pero deja la compresibilidad sin cuantificar y no permite barrer parámetros. El episodio clave es de validación interna: un compañero detecta que el extremo superior del rango se puso a ojo y el grupo lo retira o lo condiciona. Sirve para discutir qué cuenta como rango defendible y por qué un rango sin cálculo no informa la confiabilidad.

**Extracto de diálogo simulado.**

> **Fran:** Yo me la imagino como una pila de capas de agua, cada una apretando a las de abajo, así que creo que sube pareja, como una escalera. Me suena que son como 1 atmósfera cada 10 metros, pero no sé si es exacto, ¿lo usamos y vemos?  
> **Cami:** Sí, anotémoslo así. Y también pongamos que lo de 1 atm cada 10 m es aproximado, porque si el agua abajo pesa más, el rango real sería algo así como 1100 a 1150 atm, ¿te parece? Después armamos el ENTREGAMOS con eso.  
> **Fran:** Me parece, pero el 1150 me suena medio inventado, ¿de dónde sale? Pongamos "entre 1100 y 1150 atm aprox., según cuánto se comprima el agua" y que con la densidad lo afinaríamos, y la razón sigue siendo cerca de 1,7 veces.  
> **Cami:** Tienes razón, el 1150 lo puse a ojo, sin cálculo. ENTREGAMOS: unos 1100 atm o algo más según cuánto se comprima el agua, cerca de 1,7 veces los ~650 atm del robot, y con la densidad lo afinamos.  

### E3 · densidad constante sin atmósfera

| Campo | Valor |
|---|---|
| Corridas | N1_AA_r1 |
| Perfil del grupo | Tramo U, nivel N1, estilo AA. |
| Ruta observada | P3-MM → P2-RM → P4-WM → P5-INT → P6-VAL → P7-EXP → P6-VAL |
| Supuestos que emergieron | densidad del agua de mar constante (1025 kg/m³); g = 9,8 m/s²; presión atmosférica despreciable (0,1 MPa); profundidad del fondo aproximada (11.000 ± 500 m); la densidad aumenta con la profundidad (presión real algo mayor) |
| Modelo al que llegaron | hidrostático lineal |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo empieza por la fórmula y después decide los supuestos (P3 antes de P2): toma densidad constante, descarta la atmósfera por pequeña y hace un análisis de sensibilidad variando densidad y profundidad por separado. Comparado con E1, el curso ve una sensibilidad bien hecha que identifica la profundidad aproximada como la fuente principal de incertidumbre, pero que deja la compresibilidad solo como advertencia. Además, el grupo nota que la razón con el robot sale solo del cociente de profundidades: conviene discutir con el curso por qué esa razón no basta para fijar la exigencia, pues el margen de seguridad aparece al final y queda sin cuantificar.

**Extracto de diálogo simulado.**

> **Fran:** Sí, me parece: 110,5/65,3 ≈ 1,69, o sea unas 1,7 veces más, y la atmósfera (0,1 MPa) casi no cambia nada. Pero falta lo de qué tan confiable es: ¿probamos con otra densidad, tipo 1030, y vemos cuánto varía?  
> **Fran:** Sí, probemos con h: 10.045·10500 = 105.472.500 Pa, unos 105 MPa, y 10.045·11500 = 115.517.500 Pa, unos 116 MPa. Entonces el "unos 11.000" mueve como ±5 MPa, mucho más que ρ o g, que casi no cambian nada, ¿no?  
> **Fran:** Sí, escribámoslo así. Y agreguemos que el 1,7 sale solo de 11000/6500, así que ρ y g ni lo tocan, y que ρ sube un poquito con la profundidad, por lo que la presión real podría ser algo mayor, ¿te parece?  
> **Fran:** DE ACUERDO. Solo que, si queremos recomendar algo, quizá habría que sumar un margen de seguridad por encima de los 116 MPa, ¿no?  

### E4 · de agua dulce a agua de mar

| Campo | Valor |
|---|---|
| Corridas | N1_VV_r1 |
| Perfil del grupo | Tramo U, nivel N1, estilo VV. |
| Ruta observada | P1-MRS → P3-MM → P4-WM → P5-INT → P4-WM → P6-VAL → P4-WM → P6-VAL → P7-EXP → P5-INT |
| Supuestos que emergieron | densidad del agua 1000 kg/m³ (primer cálculo); densidad del agua de mar 1025 kg/m³; gravedad 9,8 m/s²; una atmósfera por cada 10 m de profundidad; la densidad podría aumentar con la profundidad (no cuantificado); densidad y gravedad iguales en ambas profundidades para la razón; profundidad del fondo incierta ±500 m |
| Modelo al que llegaron | lineal (hidrostático) |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** La ruta muestra varias vueltas entre trabajar y validar: el grupo calcula con agua dulce, lo cruza con la regla de una atmósfera cada diez metros, corrige a agua de mar y propaga la incertidumbre de la profundidad también a la razón con el robot. Frente a E1–E3, deja ver que cambiar el valor de densidad es una decisión de modelación que se revisa, no un dato fijo, lo que prepara la discusión posterior sobre qué densidad supone el valor informado. Su cierre se apoya en una imagen intuitiva de la columna apretando casi el doble; el docente puede usarla para contrastar con el modelo inadecuado R5, ya que el grupo no suma la atmósfera ni define margen de seguridad.

**Extracto de diálogo simulado.**

> **Cami:** Sí, pidámoslo, porque me imagino que abajo el agua se aprieta y se vuelve un poco más densa, así que la presión real sería algo mayor. Igual, aunque cambie, la razón con el robot seguiría siendo cerca de 1,7, ¿no?  
> **Fran:** Creo que sí, porque la densidad y la gravedad se repiten en las dos cuentas y solo cambia la profundidad, o sea 11000/6500 = 1,69. Pero el 11.000 dice "unos", ¿no deberíamos poner un margen en la respuesta, como un más o menos?  
> **Fran:** Dale, pero ese margen también mueve la razón con el robot: 10.500/6.500 = 1,62 y 11.500/6.500 = 1,77, o sea entre 1,6 y 1,8 veces. ¿Lo ponemos así, con la densidad que supusimos de 1025 anotada como supuesto?  
> **Fran:** DE ACUERDO. Me imagino la columna de agua apretando el doble casi, así que lo de 1,7 veces tiene sentido.  


Tabla agregada: ninguno de los 6 grupos simulados registró bloqueos.

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B12 | Pregunten primero: «¿Qué entienden que tienen que averiguar y qué van a comparar?». Pidan que lo digan con sus palabras antes de ayudar. Si dicen solo una profundidad, reconozcan lo que sí identificaron y sigan preguntando. | Que hagan un dibujo de la fosa con el robot en su límite de 6.500 metros, el punto de hallazgo y el fondo. Que marquen qué parte del dibujo le importa a la estructura del vehículo. | «¿Qué siente la estructura del vehículo: la profundidad misma o otra magnitud? ¿Con qué valor del robot actual compararían la del fondo?». Si el grupo razona solo con la proporción de profundidades (el modelo inadecuado R5), pregunten qué unidad usaría un ingeniero para decir cuánto resiste un vehículo. | Último recurso: dígales que la exigencia del vehículo es un umbral de resistencia y que la pregunta pide comparar la condición del fondo con la del límite del robot actual. No indiquen cómo calcular esa magnitud ni den ningún valor. |
| B23 | Pregunten: «¿Qué datos están usando y cuáles están dando por sentados sin decirlo?». Reconozcan los supuestos que ya aparecen y pidan que los escriban. | Que armen una lista de dos columnas: lo que saben con seguridad y lo que están suponiendo. Esa lista de supuestos debe incluir una justificación para cada uno. | «¿El agua es igual en toda la columna? ¿Qué ocurre en la superficie del mar que podría sumarse? ¿Qué margen de seguridad pedirían y por qué?». Como en E3, donde se descartó la atmósfera por pequeña, pidan que justifiquen cualquier supuesto que descarten. | Ofrezcan el recurso R2 (información sobre el agua de mar), que se entrega a solicitud, para decidir si tratan la densidad como un valor único o como algo que cambia hacia el fondo. Si falta el margen de seguridad, ofrezcan el recurso R3 (práctica de diseño). La elección del valor y del margen sigue siendo del grupo. |
| B34 | Pregunten: «¿Cómo pasaron de sus supuestos a una expresión o a un cálculo? Muéstrenme lo que tienen escrito». Escuchen antes de sugerir. | Que prueben a mano con dos o tres profundidades distintas, ordenen los resultados en una tabla y miren qué patrón aparece. | «Si la profundidad aumenta, ¿cómo cambia la presión? ¿Qué parámetros aparecen en su expresión y en qué unidades están? ¿Cómo llegarían a atmósferas?». Si usan una regla empírica, como el grupo de E2, pregunten qué supone y hasta dónde sería válida. | Pidan que escriban su relación con cada parámetro nombrado y que revisen las unidades hasta llegar a atmósferas. Pueden elegir libremente la herramienta. No escriban la relación por ellos ni indiquen qué parámetros usar. |
| B45 | Pregunten: «¿Qué han calculado hasta ahora y qué les falta para responder las tres preguntas del enunciado?». Reconozcan el avance antes de señalar lo pendiente. | Que ordenen los resultados en una tabla con columnas para el límite del robot y para el fondo, y que dejen una columna para anotar qué valor usaron en cada parámetro. | «¿Cuál de sus parámetros es el menos seguro? Si lo cambian, ¿cuánto se mueve su resultado?». Los grupos de E3 y E4 variaron por separado la profundidad aproximada y la densidad; pueden usar esa idea sin copiarla. | Que repitan el cálculo con tres valores del parámetro que menos conocen, entreguen un rango y no un solo número, y comparen ambas profundidades con el mismo modelo. No den ni confirmen valores numéricos. |
| B56 | Pregunten: «¿Qué le dirían a ingeniería con este resultado? ¿Qué quieren que decida?». Luego, con la cifra ya calculada, pregunten: «¿Con qué otro dato la contrastarían?». | Que escriban una frase con valor, rango y margen elegido, dicha en términos del vehículo, y que dibujen una recta o gráfico de presión contra profundidad para ubicar sus resultados. | «¿Alcanza con la razón entre profundidades para fijar la exigencia, o falta algo más? ¿Qué margen eligieron y por qué? Si tuvieran una medición a otra profundidad, ¿qué esperarían que diera su modelo?». Como en E2, donde un extremo del rango se puso a ojo y el grupo lo retiró, pidan que revisen cualquier extremo que haya salido sin cálculo. | Ofrezcan el recurso R3 (práctica de diseño) si no han fijado un margen. Entreguen el recurso R4 (valor de presión informado) solo cuando el grupo ya tenga su predicción para esa profundidad y pidan que comparen numéricamente. Que ellos expliquen la diferencia y decidan si modifican el modelo. |
| B67 | Pregunten: «¿Qué le dirían al equipo de ingeniería para que confíe en su recomendación? ¿Qué no saben todavía?». Reconozcan lo que el grupo ya declaró sobre su incertidumbre. | Que armen un esquema de tres partes para el informe: el modelo elegido y sus supuestos, el rango con el margen, y los límites de la estimación. | «¿Qué dato adicional mejoraría más su estimación? ¿Qué parte de su respuesta es más débil y cómo lo dirían con honestidad?». El grupo de E3 identificó la profundidad aproximada como la principal fuente de incertidumbre y sugirió un margen sin cuantificarlo; el de E1 condicionó su recomendación a pedir más datos. Pregunten si su grupo tiene algo comparable. | Último recurso: propongan que ordenen el informe en lo que afirman, con qué supuestos y qué datos pedirían. No corrijan ni completen el contenido; el modelo y el rango deben seguir siendo del grupo. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E2 (regla de una atmósfera cada diez metros): se anticipa que muchos grupos partirán de una regla empírica y es la ruta más accesible. Permite abrir con un rango y discutir por qué un extremo puesto a ojo no informa la confiabilidad.
2. Segundo E4 (de agua dulce a agua de mar): se secuencia desde la regla hacia una decisión de modelación revisable, ya que cambiar la densidad no es cambiar un dato fijo. Prepara después la discusión sobre qué densidad supone el valor informado, y sirve para contrastar su cierre intuitivo («la columna apretando casi el doble») con el modelo inadecuado R5.
3. Tercero E3 (densidad constante sin atmósfera): se selecciona porque tiene una sensibilidad bien hecha, pero omite la atmósfera, y su razón sale solo del cociente de profundidades. Se monitorea si el curso nota esa limitación y que el margen de seguridad quedó sin cuantificar.
4. Cuarto E1 (corrección por compresibilidad): se conecta con E2, E3 y E4 para mostrar cómo la compresibilidad pasa de advertencia cualitativa a supuesto cuantificado y cómo se declara la incertidumbre por fuentes. Se cierra señalando que tampoco fija margen ni presión de diseño, que es lo que pide ingeniería.
5. No se presenta primero la ruta del docente ni se privilegia una solución; se pide al curso que decida cuál de las cuatro respuestas recomendaría y por qué.

### Preguntas

- ¿Qué supuestos escribió cada grupo y cuáles dejó sin decir? Por ejemplo, ¿se sumó la atmósfera de la superficie, como en E1 y E2, o se descartó, como en E3?
- ¿Qué diferencia hay entre tratar la densidad como un valor único y como algo que cambia hacia el fondo? ¿Cuánto movió eso el resultado en E1 y en E4?
- En E3 y E4 la razón con el robot salió del cociente de profundidades. ¿Por qué eso funciona en el modelo hidrostático simple, pero no basta para fijar la exigencia de diseño?
- ¿Qué parámetro mueve más la presión del fondo: la profundidad aproximada, la densidad o la compresibilidad? ¿Cómo lo supieron?
- En E2, ¿qué hace defendible un rango? ¿Qué le faltó al extremo superior que se retiró?
- ¿Qué margen de seguridad pondrían y con qué criterio? ¿Qué cambia en la recomendación si el margen cambia?
- ¿Hasta qué profundidad confían en cada modelo y qué dato pedirían para mejorarlo?

### Contraste con la evidencia independiente

Después de que cada grupo muestre su predicción, entregue el recurso R4: el valor de presión que la noticia atribuye a Live Science para unos 6.100 metros (592 atmósferas). Es la evidencia de validación prevista y se da solo después de modelar. Pida que cada grupo evalúe su modelo a esa profundidad y compare numéricamente. Luego pregunten qué densidad supone esa cifra: un modelo de densidad constante da 592 atmósferas con agua dulce y unas 606 a 615 con agua de mar. La noticia no dice cómo se obtuvo el valor, así que la diferencia no prueba un error del grupo: pidan que cada uno la explique (densidad que supone la fuente, redondeo, compresibilidad) y decida si modifica su modelo. Cierren comparando cuántos modelos habrían coincidido con esa cifra y por qué, sin agregar datos que no estén en la tarea. Ningún grupo simulado recibió esta tarjeta, así que este paso no tiene escenario de ejemplo. En cambio, cuatro de los seis grupos simulados pidieron la densidad del agua: es probable que los grupos reales pidan el recurso R2.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** La variante hacia abajo (S2) conviene si el grupo universitario no domina ecuaciones diferenciales, si hay estudiantes de secundaria superior o si en el diagnóstico de la primera sesión los grupos no logran plantear una relación presión–profundidad. Se mantiene el contexto y se cambia lo siguiente: se pide una sola estimación de la presión en el fondo y en el límite del robot, con densidad del agua constante y libertad para elegir la herramienta; se omite la comparación de modelos y la sensibilidad se reduce a probar dos valores de densidad. La tarea no tiene variante hacia arriba. Si algún grupo avanza mucho antes que los demás, no se cambia el enunciado: se le orienta hacia el contraste entre modelos y la sensibilidad más amplia que ya contempla el análisis a priori: la ecuación con compresibilidad y el barrido de sensibilidad.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa breve de estimación con otra noticia, donde escriban supuestos antes de calcular y den un rango en lugar de una cifra, y se acostumbren a pedir información adicional. Para esta tarea sirve además practicar la conversión de unidades. La tarea funciona como parte de una secuencia de iniciación a la modelación en nivel universitario (con la variante S2 si el grupo es de secundaria superior), no como diagnóstico aislado: sus dos sesiones permiten pasar por todas las fases del ciclo, incluida la validación con datos posteriores.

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
| Noticia | https://www.dw.com/es/un-robot-baja-a-6-000-metros-y-halla-erupciones-explosivas-que-la-ciencia-daba-por-imposibles/a-80080956?maca=spa-rss-sp-cyt-1012-rdf |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 24/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-01) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-01) |
| Commit | — |

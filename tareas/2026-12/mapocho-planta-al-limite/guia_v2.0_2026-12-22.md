# Guía docente · ¿Llegó la planta de Los Bronces a su límite?

Tarea `2026-12-mapocho-planta-al-limite-v2` · guía versión 2 · 2026-12-22. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | ¿Llegó la planta de Los Bronces a su límite? |
| Noticia | CIPER Chile, «Descargas al río Mapocho: Anglo American no reportó a la SMA falla en su planta de tratamiento de aguas que agudizó la crisis», 2026-12-22, https://www.ciperchile.cl/2026/12/22/descargas-al-rio-mapocho-anglo-american-no-reporto-a-la-sma-falla-en-su-planta-de-tratamiento-de-aguas-que-agudizo-la-crisis/ |
| Nivel principal | S (S1) |
| Variantes | P; S |
| Contenidos | razones y tasas; conversión de unidades; porcentaje de variación; comparación de escenarios |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 23/24 |
| Versión y fecha | v2 · 2026-12-22 |
| Cambios | rev. de la guía: correcciones de la revisión humana 2 (Carlos Rojas Bruna): definición de refino según la nota, las dos lecturas del 22 %, E2 y E4 según sus trazas. |

## 1. Meta de la clase (C1)

Observar cómo cada grupo decide qué agua y qué capacidad compara para responder si la planta de Los Bronces estuvo dentro de sus límites, y cómo revisa ese modelo cuando lo contrasta con la sobrecarga mínima señalada por el geólogo. Interesa más la calidad de los supuestos y de la revisión que el valor numérico final.

**Contenido.** Razones y tasas, conversión de unidades (L/s a m³/h), porcentaje de variación y comparación de escenarios.

**Subcompetencias de modelación.**

- Comprender la situación: distinguir qué mide cada actor (refino procesado, capacidad de recirculación, sobrecarga) y en qué unidades (P1-MRS)
- Simplificar: decidir qué agua cuenta y si la capacidad se toma completa o reducida por trabajar con una sola línea de cal (P2-RM)
- Matematizar: elegir una unidad común, expresar la comparación como razón o diferencia y tratar un caudal adicional o un factor de capacidad efectiva como parámetro (P3-MM)
- Trabajar con el modelo: convertir unidades y calcular razones, porcentajes y umbral (P4-WM)
- Interpretar resultados como respuesta periodística condicionada a supuestos (P5-INT)
- Validar el modelo contra un dato independiente y revisar los supuestos (P6-VAL)
- Comunicar con un gráfico en una misma unidad y una conclusión breve (P7-EXP)

**Meta social.** Trabajo cooperativo en grupos pequeños: explicitar y discutir en voz alta los supuestos, y acordar una conclusión que el grupo pueda defender ante otro grupo.

**Evidencia que se recoge.**

- Lista rotulada de magnitudes con sus unidades y la pregunta reformulada con palabras propias (P1-MRS)
- Lista escrita de supuestos y solicitud de información sobre qué otras aguas circulaban (P2-RM)
- Expresiones planteadas, por ejemplo 2.200 dividido por la capacidad en m³/h, o 2.200 más x comparado con la capacidad (P3-MM)
- Cálculos con la conversión y sus resultados (P4-WM)
- Frase de conclusión condicionada a los supuestos elegidos (P5-INT)
- Comparación escrita entre el resultado del modelo y el 22%, con el caudal adicional o la capacidad efectiva ajustados (P6-VAL)
- Gráfico de barras con caudal normal, caudal de la contingencia y capacidad en m³/h, más una conclusión de dos oraciones (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Conversión de unidades y razones | S1 | Convertir 880 L/s a m³/h y calcular las razones 2.200/1.300 y 2.200/3.168 como porcentajes. |
| R2 | Comparación aditiva en una misma unidad | P | Expresar todo en m³/h y trabajar con diferencias: 2.200 − 1.300 y 3.168 − 2.200. |
| R3 | Caudal adicional desconocido con umbral | S2 | Plantear 2.200 + x frente a 3.168 y despejar el umbral x*, graficando el porcentaje de uso en función de x. |
| R4 | Capacidad efectiva reducida | S2 | Tomar la capacidad efectiva como f por 3.168 y estudiar la razón 2.200/(f por 3.168) para distintos valores de f. |

### Modelo inadecuado (RX)

Dividir 2.200 por 880 sin convertir unidades y concluir que el caudal fue 2,5 veces la capacidad. Mezcla m³/h con L/s: 880 L/s equivalen a 3.168 m³/h y la razón real con solo refino es ≈ 0,69.

### Solución de referencia

1) Convertir la capacidad: 880 L/s por 3.600 s/h = 3.168.000 L/h = 3.168 m³/h. 2) Comparar contingencia con normal: 2.200 dividido por 1.300 ≈ 1,69, es decir ≈ 69% más (diferencia de 900 m³/h). 3) Comparar con la capacidad usando solo el refino: 2.200 dividido por 3.168 ≈ 0,69, o sea ≈ 69% de uso y un margen de 968 m³/h (≈ 31%); en condición normal el uso era ≈ 41%. 4) Con solo el refino, la afirmación de la SMA sería coherente. 5) Explorar supuestos: con la información de que los deshielos aumentaron el agua contaminada, plantear un caudal adicional x de otras aguas; se supera la capacidad cuando 2.200 + x > 3.168, es decir x > 968 m³/h. Alternativamente, si la capacidad efectiva es una fracción f de 3.168, hay sobrecarga cuando f < 0,69. 6) Validar con el 22%, que la nota expresa como porcentaje del agua circulante y admite más de una lectura. Si se lee como exceso sobre la capacidad: caudal total ≈ 1,22 por 3.168 ≈ 3.865 m³/h, o sea ≈ 1.665 m³/h además del refino, o una capacidad efectiva ≈ 2.200 dividido por 1,22 ≈ 1.803 m³/h (≈ 57% de 3.168). Si se lee como la fracción del agua circulante que excede la capacidad: caudal total ≈ 3.168 dividido por 0,78 ≈ 4.062 m³/h, o sea ≈ 1.862 m³/h además del refino, o una capacidad efectiva ≈ 0,78 por 2.200 ≈ 1.716 m³/h. 7) Concluir con la salvedad de qué agua y qué capacidad se cuentan. Resultado: Con solo el refino, el caudal de la contingencia es ≈ 69% mayor que el normal y equivale a ≈ 69% de la capacidad de 3.168 m³/h: dentro de la capacidad. Según cómo se lea el porcentaje, la sobrecarga mínima de 22% requiere entre ≈ 1.665 y ≈ 1.862 m³/h adicionales al refino, o una capacidad efectiva de a lo más ≈ 1.716 a 1.803 m³/h. La conclusión defendible: lo que diga la SMA o el geólogo depende de qué agua y qué capacidad se estén contando.

**Rango aceptable.** Aumento respecto de lo normal: 65% a 70%. Uso de la capacidad con solo refino: 68% a 70%. Caudal adicional necesario para superar la capacidad: ≈ 950 a 1.000 m³/h. Caudal adicional compatible con el 22%: ≈ 1.600 a 1.900 m³/h, según la lectura del porcentaje. Se acepta cualquier conclusión que declare qué agua y capacidad compara y con qué supuestos, y que revise su modelo tras contrastar con el 22%.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Las tres cifras de partida vienen de actores distintos y en unidades distintas (m³/h de refino y L/s de capacidad), y el grupo puede leerlas como directamente comparables o confundir refino, capacidad y sobrecarga como si midieran lo mismo. Eso frena el paso a simplificar (B12). |
| P2-RM | Es probable tomar el refino como si fuera toda el agua que circuló y la capacidad citada como completa, sin explicitar esos supuestos. Cuesta ver que puede haber otras aguas (por ejemplo por deshielo) y que trabajar con una sola línea de cal pudo reducir la capacidad efectiva. Tampoco suele declararse que el caudal se mantuvo constante ni que las cifras se miden en puntos comparables (B23). |
| P3-MM | Elegir una unidad común y decidir entre razón o diferencia no es evidente. Plantear un caudal adicional desconocido x o un factor de capacidad efectiva como parámetro es abstracto para el nivel. El modelo inadecuado previsible es dividir 2.200 por 880 sin convertir y concluir 2,5 veces la capacidad, mezclando m³/h con L/s (B34). |
| P4-WM | Errores al convertir litros por segundo a metros cúbicos por hora (factor de tiempo y de volumen). Además, el aumento respecto de lo normal y el uso de la capacidad dan valores muy parecidos (≈ 69% en ambos casos) y pueden confundirse como una sola magnitud. El despeje del umbral de x también puede trabar (B45). |
| P5-INT | Tendencia a cerrar con un sí o un no sin decir qué agua y qué capacidad se compararon, o a repetir resultados numéricos sin traducirlos a una respuesta útil para periodistas. Se pierde el margen y el supuesto sobre el agua adicional (B56). |
| P6-VAL | El primer modelo, con solo refino, no reproduce la sobrecarga de 22%. El grupo puede descartar el dato del geólogo sin examinarlo, dar por malo su propio cálculo sin revisar supuestos, o dudar sobre sobre qué base se aplica el porcentaje (agua circulante o capacidad). Cuesta pasar de contrastar a ajustar caudal adicional o capacidad efectiva (B67). |
| P7-EXP | El gráfico puede mezclar unidades entre las barras de caudal normal, de la contingencia y de capacidad. La conclusión breve puede quedar sin la salvedad sobre qué agua y qué capacidad se cuentan. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1) | 75 min | Leen el enunciado y los datos de partida (R1), reformulan la pregunta con palabras propias y rotulan cada magnitud con su unidad. Escriben sus supuestos, eligen una unidad común y construyen un primer modelo. Pueden pedir información adicional, por ejemplo sobre qué otras aguas circulaban (R2). | Circula y diagnostica sin intervenir aún: pregunta qué han hecho hasta ahora, qué mide cada cifra y en qué unidad está, qué agua están contando. No entrega regla, conversión ni resultado. Entrega R2 solo si el grupo lo solicita. Anota qué ruta sigue cada grupo y si aparece el modelo inadecuado. |
| Puesta en común (sesión 1) | 15 min | Dos o más grupos con modelos distintos presentan brevemente qué compararon, con qué unidad y con qué supuestos. El resto pregunta por qué eligieron esos supuestos. | Selecciona producciones que muestren rutas diversas (comparación aditiva, razones, caudal adicional, capacidad efectiva) y, si aparece, la comparación sin unidad común. No declara cuál es la correcta; pide que cada grupo explique qué agua y qué capacidad comparó. Deja abierta la pregunta de qué dato independiente permitiría contrastar. |
| Comprensión y trabajo grupal: contraste con el dato independiente (sesión 2) | 35 min | Retoman su modelo, deciden si piden la estimación del geólogo (R4) y la contrastan con su resultado. Revisan supuestos (caudal adicional o capacidad efectiva) y vuelven a calcular. | Circula y diagnostica: pregunta qué dice su modelo frente a la estimación, qué supuesto cambiarían y por qué. Entrega R4 solo si el grupo lo pide. Ante un bloqueo, usa primero la ayuda mínima (una pregunta sobre qué han probado) y no ofrece valores, ecuaciones ni conclusión. |
| Puesta en común (sesión 2) | 20 min | Comparan cómo cada grupo ajustó el modelo tras el contraste y qué conclusión sostiene. Discuten qué diferencias vienen de supuestos distintos y cuáles de errores de cálculo. | Modera, ordena las presentaciones de modo que se vean varias interpretaciones del mismo dato y pregunta por qué los resultados difieren. No corrige el resultado desde el pizarrón; devuelve la pregunta al grupo. |
| Validación y cierre (sesión 2) | 35 min | Elaboran el gráfico de barras en una misma unidad y redactan la conclusión de dos oraciones para los periodistas, con su salvedad sobre qué agua y capacidad se cuentan. Cada grupo revisa su propia conclusión frente a su contraste con el dato del geólogo. | Pide que cada conclusión nombre sus supuestos y su grado de seguridad. Cierra con una síntesis de las decisiones de modelación observadas (qué agua, qué capacidad, qué unidad) y de cómo se revisó el modelo, sin imponer un único resultado. |

**Agrupamiento.** Grupos pequeños y estables durante las dos sesiones, para que cada integrante pueda verbalizar sus supuestos. Antes de decidir en grupo, cada estudiante anota brevemente su idea de qué agua cuenta.

**Roles.** Roles rotativos entre sesiones: quien lee y reformula la pregunta, quien lleva la lista de supuestos, quien calcula y quien prepara la comunicación. El docente no asigna roles de decisión sobre el modelo: el grupo acuerda sus supuestos.

**Producciones que se registran.**

- Lista rotulada de magnitudes con unidades y pregunta reformulada
- Hoja de supuestos con las solicitudes de información realizadas
- Hoja de modelo y cálculos (incluye los ajustes tras el contraste)
- Comparación escrita entre el resultado del modelo y el 22%
- Gráfico de barras en m³/h con caudal normal, caudal de la contingencia y capacidad
- Conclusión de dos oraciones para periodistas, con su salvedad

**Tecnología.** Se permite calculadora en P4-WM (conversión y cálculos) y hoja de cálculo o graficador en P4-WM para explorar valores de x o de la capacidad efectiva, y en P7-EXP para el gráfico de barras. No se usa para decidir supuestos (P2-RM), plantear el modelo (P3-MM) ni redactar la conclusión (P5-INT, P7-EXP): esas decisiones son del grupo.

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · capacidad convertida a m³/h

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1 |
| Perfil del grupo | Tramo S1, nivel N2, estilo VV. |
| Ruta observada | P1-MRS → P4-WM → P5-INT → P6-VAL → P2-RM → P5-INT → P7-EXP |
| Supuestos que emergieron | 1 m³ = 1.000 L y 1 h = 3.600 s; la capacidad de recirculación al embalse no es necesariamente la capacidad de procesamiento de la planta; importa si el caudal de 2.200 m³/h fue un peak o un promedio sostenido |
| Modelo al que llegaron | proporcional (razones) |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Es la corrida más cercana a la ruta R1 de la tarea. El grupo convierte la capacidad de la SMA a m³/h y expresa el refino como razón de esa capacidad. Luego vuelve a simplificar (P2-RM después de P6-VAL) y separa la capacidad de recirculación de la capacidad de la línea de cal. Frente a E2 y E3, que convierten el refino a L/s, el curso ve que elegir la unidad común cambia qué razón queda a la vista: porcentaje de uso de la capacidad o comparación en L/s. Ni este grupo ni los demás plantean agua adicional al refino ni piden la estimación del geólogo. Ese es el contraste que el docente puede abrir en la puesta en común.

**Extracto de diálogo simulado.**

> **Fran:** Sí po, hay que pasarlo todo a lo mismo. Yo creo que 1 m³ son 1.000 litros y una hora tiene 3.600 segundos, entonces 880 L/s serían 880 × 3.600 ÷ 1.000 = 3.168 m³/h, ¿cierto?  
> **Cami:** A ver, 880 × 3.600 = 3.168.000 L/h, y dividido en 1.000 da 3.168 m³/h, ¿cierto? Entonces 2.200 queda bajo 3.168, pero igual no sé si eso prueba que la planta no se sobrecargó.  
> **Cami:** Ya po, entonces anotemos: 2.200 es 69% de 3.168 (2.200 ÷ 3.168 ≈ 0,69), pero eso solo dice que está bajo el límite de recirculación, no que la línea de cal alcanzara. ¿Cómo lo escribimos, que "no hay evidencia de que superara 880 L/s, pero falta la capacidad de la cal"?  

### E2 · bloqueo al matematizar

| Campo | Valor |
|---|---|
| Corridas | N1_VV_r1 |
| Perfil del grupo | Tramo S1, nivel N1, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P3-MM → P4-WM → P5-INT → P6-VAL → P7-EXP |
| Supuestos que emergieron | 1 m³ = 1.000 L y 1 h = 3.600 s para convertir; El 880 L/s corresponde solo a la rama que vuelve al embalse, no a todo el caudal de la planta; El refino se reparte entre recirculación al embalse y descarga al río en proporción desconocida; Con una sola línea de cal la neutralización podría no alcanzar |
| Modelo al que llegaron | conversión de unidades |
| Dónde se trabaron y cómo se destrabaron | B23: Resolución entre pares (peer). En los turnos 1 y 2 el grupo duda de si puede comparar L/s con m³/h, y Fran no recuerda cómo tratar la hora. En el turno 3 Cami imagina baldes de mil litros que salen en una hora y propone dividir por los segundos de la hora. Con esa imagen el grupo plantea la conversión y avanza a calcular. |

**Qué aprende el curso.** El grupo detecta a tiempo el riesgo del modelo inadecuado RX, que es comparar cifras en unidades distintas. Lo resuelve con una imagen concreta y no con una regla recordada. Además deja anotado como supuesto que el refino se reparte entre embalse y río en una proporción desconocida, aunque su modelo se queda en la conversión de unidades. Comparado con E1, el curso ve que el mismo dato puede llevarse a L/s o a m³/h. También ve que ese supuesto convierte la pregunta en un dato que hay que pedir.

**Extracto de diálogo simulado.**

> **Cami:** A ver, me imagino la tubería con el medidor y las dos agujas, una en 1.300 y otra en 2.200. Pero el 880 viene en L/s y los otros en m³/h, ¿se pueden comparar así nomás?  
> **Fran:** Yo creo que no, porque un lado habla de litros cada segundo y el otro de metros cúbicos cada hora. [dibujo: un balde grande rotulado "1 m³ = 1.000 L" al lado del medidor] ¿Pasamos todo a litros por segundo? Pero no me acuerdo cómo se hace con la hora.  
> **Cami:** Me imagino los baldes de mil litros: en una hora salen 2.200 baldes, o sea 2.200 × 1.000 = 2.200.000 L, y como una hora tiene 3.600 segundos hay que dividir. ¿Probamos 2.200.000 ÷ 3.600 en la calculadora?  

### E3 · calcular primero y suspender la conclusión

| Campo | Valor |
|---|---|
| Corridas | N4_AA_r1 |
| Perfil del grupo | Tramo S1, nivel N4, estilo AA. |
| Ruta observada | P4-WM → P6-VAL → P4-WM → P5-INT → P7-EXP |
| Supuestos que emergieron | se compara solo el caudal de refino con la capacidad de recirculación; los 880 L/s son capacidad de recirculación al embalse, no capacidad de la planta de cal; la capacidad de la planta con una sola línea de cal es desconocida |
| Modelo al que llegaron | proporcional (razones) |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo entra directo a calcular, sin una fase explícita de comprensión. Valida enseguida preguntándose si compara cosas equivalentes, y declara por escrito que solo cuenta el refino. Así deja visible el supuesto que la tarea pide revisar. Frente a E1 y E2, el curso ve que declarar el supuesto no basta: hay que explorarlo como parámetro (agua adicional o capacidad reducida) en vez de solo listar datos faltantes y concluir que no se puede afirmar nada.

**Extracto de diálogo simulado.**

> **Fran:** Sí, 2.200 / 3,6 ≈ 611 L/s, y los 1.300 m³/h serían ≈ 361 L/s, así que ambos quedan bajo 880. Pero ojo: los 880 L/s son la capacidad de recirculación al embalse, no la capacidad de la planta, ¿estamos comparando cosas equivalentes?  
> **Cami:** Buen punto, Fran: 611 < 880 solo dice que el caudal de refino cabría en la recirculación, pero no que la planta de cal haya dado abasto. Habría que pedir la capacidad de diseño de la planta con una sola línea de cal, ¿lo anotamos?  
> **Cami:** Ojo, Fran: 2.200/1.300 ≈ 1,69 es un aumento de 69%, sí, pero eso no prueba que se superó el límite, porque no sabemos el límite de la planta. Propongo concluir que con estos datos no se puede afirmar ni que estuvo dentro ni que se excedió, ¿lo escribimos así?  

### E4 · flujos separados y validación por las fuentes

| Campo | Valor |
|---|---|
| Corridas | N4_VV_r1 |
| Perfil del grupo | Tramo S1, nivel N4, estilo VV. |
| Ruta observada | P3-MM → P2-RM → P4-WM → P5-INT → P7-EXP |
| Supuestos que emergieron | 2.200 m³/h es el caudal que entra a la planta; 880 L/s es la capacidad de devolución al embalse, un flujo distinto del procesado; parte del caudal podría ir al río y no al embalse; los datos de la empresa y la SMA son confiables solo en forma parcial |
| Modelo al que llegaron | razones proporcionales |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El grupo matematiza antes de simplificar y separa con un dibujo el caudal que entra a la planta del que vuelve al embalse. Su ruta registrada no tiene una fase P6-VAL, aunque la corrida quedó marcada como validada: la seguridad de la conclusión la apoya en que los datos de la empresa y la SMA son confiables solo en parte, y no en contrastar su modelo con otro dato. Comparado con E1 y E3, el curso discute qué significa validar en esta tarea: revisar el modelo frente a una evidencia externa, no solo calificar a quien entrega los datos.

**Extracto de diálogo simulado.**

> **Fran:** Ya, 880 × 3600 da 3.168 m³/h, así que 2.200 queda debajo. Pero me dibujo la planta con una tubería que va al embalse [dibujo: planta, flecha al embalse, flecha al río], y ¿esos 880 L/s son lo mismo que lo que procesa la planta?  
> **Cami:** Buena, Fran, no son lo mismo: 2.200 m³/h es lo que entra a la planta y 880 L/s es lo que se puede devolver al embalse, así que en tu dibujo serían flechas distintas. Para decir si se superó el límite habría que saber cuánto de esos 2.200 iba por la flecha al embalse y cuánto quedaba para el río.  
> **Fran:** Entonces escribamos que el caudal fue como 70% sobre lo normal y que, en L/s (unos 611), quedó bajo los 880 de recirculación. Pero no podemos decir que estuvo dentro de sus límites porque falta la capacidad de la cal, y los datos son de la empresa y la SMA, así que seguridad media, ¿ya?  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B23 | 1/6 | 17 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B23 | Pregunten primero: «¿Qué han escrito hasta ahora y qué cifras quieren comparar?». Si dudan de comparar litros por segundo con metros cúbicos por hora, reconozcan que la duda es buena y pídanles que expliquen cuál es el problema. | Pidan que hagan un dibujo de la situación: la planta, el medidor con 1.300 y 2.200, y una flecha hacia el embalse rotulada con 880 L/s. Que anoten la unidad junto a cada cifra. | Pregunten: «¿Qué unidad tendría que tener cada cifra para poder compararlas? ¿Y qué agua entra en la cuenta: solo el refino u otra más?». Si falta decidir qué agua cuenta, ofrezcan el recurso a solicitud R2 (observación sobre el agua que circuló durante la contingencia) cuando lo pidan. | Último recurso, como en E2: propongan imaginar baldes de mil litros que salen en una hora y pidan que escriban cuántos litros salen en una hora y cómo se relaciona eso con los segundos. No digan la cifra convertida ni la razón que resulta; cada grupo debe hacer el cálculo y decidir qué agua incluye. |
| B12 | Pregunten: «¿Qué mide cada actor: la empresa, la SMA y quienes hablan de sobrecarga? ¿Cómo dirían la pregunta con sus palabras?». | Pidan una lista rotulada de magnitudes (refino procesado, capacidad de recirculación, sobrecarga), cada una con su unidad. | Pregunten: «¿Cuáles de estas cifras están en la misma unidad y cuáles no? ¿Todas se refieren a la misma agua?». | Pidan que ubiquen en su lista las cifras 2.200, 1.300 y 880 con su unidad y que marquen cuáles no se pueden comparar tal como están escritas. No indiquen cómo pasarlas a una misma unidad ni qué resulta. |
| B34 | Pregunten: «¿Qué quieren comparar y qué han puesto en el papel hasta ahora?». | Pidan un esquema de barras con el caudal normal, el de la contingencia y la capacidad, aunque sea de forma aproximada. | Pregunten: «¿Qué expresión muestra cuánto representa una cantidad de la otra y cuál muestra cuánto falta? ¿Hay alguna cantidad de agua que no conozcan y que convenga nombrar con una letra?». | Pidan que prueben dos formas de comparar, una que mire la diferencia y otra que mire cuántas veces cabe una cantidad en la otra, y que digan qué ventaja tiene cada una. No escriban la expresión por ellos. |
| B45 | Pregunten: «¿Qué cálculo están haciendo y qué unidad tiene cada número que usan?». | Pidan que revisen sus cálculos paso a paso, escribiendo la unidad al lado de cada resultado intermedio. | Pregunten: «Si una división mezcla metros cúbicos por hora con litros por segundo, ¿qué significa el resultado? ¿Qué esperarían que pasara con el cociente si ambos estuvieran en la misma unidad?». Esto ayuda a detectar un error como RX, sin dar el resultado correcto. | Propongan la imagen de los baldes de mil litros por hora y pidan que reconstruyan ellos mismos el paso de litros por segundo a metros cúbicos por hora. No entreguen el valor convertido ni los porcentajes. |
| B56 | Pregunten: «¿Qué le dirían hoy a los periodistas y qué tan seguros están?». | Pidan que redacten la conclusión en una o dos frases y que subrayen en ella los supuestos que usaron. | Pregunten: «¿Su frase dice qué agua y qué capacidad están contando? ¿Qué cambiaría en la conclusión si cambiara alguno de esos supuestos?». En E3 el grupo declaró el supuesto pero concluyó que no se puede afirmar nada, y en E4 se apoyó solo en la confiabilidad de las fuentes. Hay que ayudarles a pasar de listar lo que falta a explorarlo. | Ofrezcan la estructura «si solo se cuenta ___, entonces ___; si además circuló ___, entonces ___» para que la completen con sus propios resultados. No pongan ninguna cifra ni la conclusión. |
| B67 | Pregunten: «¿Cómo comprobaron su modelo? ¿Con qué dato, aparte de los que usaron para construirlo?». | Pidan que anoten qué dato independiente les serviría para comprobar su resultado y quién podría aportarlo. | Pregunten: «¿Qué información externa sobre la sobrecarga podrían pedir? Si su modelo no coincidiera con ella, ¿qué supuestos revisarían primero?». Si piden la estimación del geólogo, ofrezcan el recurso a solicitud R4. | Entreguen el recurso R4 si aún no lo pidieron y pregunten: «¿Su modelo reproduce esa sobrecarga? Si no, ¿qué valores de agua adicional o de capacidad efectiva la harían compatible?». No digan qué valores resultan ni cuál es la conclusión. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E2 (bloqueo al matematizar): anticipa el riesgo de comparar litros por segundo con metros cúbicos por hora y muestra cómo se destrabó con una imagen concreta. El docente monitorea qué grupos pasaron por esa traba y no parte de su propia ruta.
2. Segundo E1 (capacidad convertida a m³/h): permite seleccionar una solución cercana a la ruta R1 y mostrar el refino como razón de la capacidad. Luego contrasta con E2, que llevó el mismo dato a otra unidad, para conectar la elección de unidad común con la razón que queda a la vista.
3. Tercero E3 (calcular primero y suspender la conclusión): secuencia un grupo que dejó explícito el supuesto de que solo cuenta el refino, pero que concluyó que no se puede afirmar nada. Sirve para discutir que declarar el supuesto no basta, hay que explorarlo.
4. Cuarto E4 (flujos separados y validación por las fuentes): cierra con un grupo que separó con un dibujo lo que entra a la planta de lo que vuelve al embalse, pero apoyó su seguridad en la confiabilidad de las fuentes. Conecta con el contraste con la evidencia independiente y con la pregunta de qué significa validar aquí.

### Preguntas

- ¿Qué agua está contando cada grupo: solo el refino o también otras aguas que circularon, por ejemplo por deshielo? ¿Dónde quedó escrito ese supuesto?
- ¿Qué capacidad compararon: la de recirculación al embalse o la de la planta con una sola línea de cal? ¿Se miden en puntos comparables del sistema?
- ¿Por qué E1 y E3 llevan el dato a unidades distintas y qué cambia en lo que se ve? ¿Qué ruta les pareció más eficiente y por qué?
- ¿Qué pasa con el modelo inadecuado RX, que compara cifras sin convertir? ¿Cómo lo detectó el grupo de E2?
- ¿Qué significa validar en esta tarea? ¿Es lo mismo confiar en la fuente que contrastar el modelo con un dato independiente?
- ¿Qué valores de agua adicional o de capacidad efectiva harían compatible la sobrecarga, y hasta dónde llega un modelo que supone el caudal alto constante?

### Contraste con la evidencia independiente

Pidan a cada grupo que escriba el resultado de su modelo con solo el refino: la afirmación de la SMA sería coherente, con alrededor de 69% de uso y sin sobrecarga. Después entreguen o pidan el recurso R4, la estimación del geólogo, que señala una sobrecarga mínima de 22% del agua circulante según el expediente de la SMA. Con ese dato independiente, el grupo compara su resultado con el 22% y comprueba que el modelo inicial no reproduce la sobrecarga. Eso obliga a revisar supuestos, ya sea un caudal adicional de otras aguas, con el recurso R2 sobre los deshielos como apoyo, o una capacidad efectiva reducida por trabajar con una sola línea de cal. Después buscan qué valores los vuelven compatibles con el 22%. Como referencia para el docente, el caudal adicional compatible está entre ≈ 1.600 y 1.900 m³/h, según cómo se lea el porcentaje, pero no se entrega antes de que los grupos lo calculen. Se cierra con una conclusión que diga qué agua y qué capacidad se cuentan, y que muestre que ningún escenario de los presentados había pedido este dato.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** Variante hacia abajo (tramo P): úsala si el grupo es de primaria o si la conversión entre L/s y m³/h sería un obstáculo que impediría llegar a modelar. El enunciado entrega además la capacidad ya expresada por hora (3.168 m³/h, cifra de la noticia, párrafo 22) y la pregunta se centra en cuánto más que lo normal trabajó la planta y si el caudal de la contingencia supera esa capacidad. La validación se hace solo comparando con las cifras de la noticia y no se trata la sobrecarga del geólogo; por eso se pierde la revisión de supuestos de P6-VAL y la decisión de convertir unidades de P1-MRS y P4-WM. Variante hacia arriba (tramo S2): úsala con grupos que ya dominan la conversión y las razones, o con grupos que terminan antes y necesitan ampliar. Se pide además explorar qué caudal adicional o qué capacidad efectiva reducida haría compatible la afirmación de sobrecarga, con sensibilidad sobre un rango de supuestos y comparando al menos dos interpretaciones del porcentaje de sobrecarga. Ninguna de las dos variantes es null. La versión base está pensada para el tramo S1; con la variante hacia arriba se deben reservar los tiempos de la sesión 2 para el análisis de sensibilidad.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa corta con una noticia que traiga cifras en unidades distintas, para que listen qué mide cada cifra y escriban supuestos antes de calcular, sin pedir aún un modelo completo ni validación. Esta tarea, con sus dos sesiones y su paso de contrastar con un dato independiente, funciona mejor como iniciación avanzada o como parte de una secuencia de modelación, y no como primer contacto con el ciclo ni como diagnóstico inicial.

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
| Noticia | https://www.ciperchile.cl/2026/12/22/descargas-al-rio-mapocho-anglo-american-no-reporto-a-la-sma-falla-en-su-planta-de-tratamiento-de-aguas-que-agudizo-la-crisis/ |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 23/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-22) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-22) |
| Commit | — |

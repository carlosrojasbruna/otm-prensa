# ¿Cuántos nombres hay que revisar para creerle a la cifra?

Tarea `2026-12-verificar-cifra-de-liberados` · versión 1 · 2026-12-15 · nivel U · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-verificar-cifra-de-liberados
titulo: ¿Cuántos nombres hay que revisar para creerle a la cifra?
estado: verificada
version: 1
fecha: '2026-12-15'
noticia:
  noticia_id: 2026-12-14-france24-delcy-rodriguez-anuncia-indultos-para-mas
  medio: France 24 (español)
  titulo: Delcy Rodríguez anuncia indultos para más de 1.000 detenidos en Venezuela
  fecha: '2026-12-14'
  url: https://www.france24.com/es/am%C3%A9rica-latina/20261214-delcy-rodr%C3%ADguez-anuncia-indultos-para-m%C3%A1s-de-1-000-detenidos-en-venezuela
  resumen_propio: La presidenta encargada de Venezuela anunció un decreto de perdón para más de mil personas procesadas por hechos de carácter político. Según el gobierno, cerca de trescientas seguían privadas de libertad y el resto enfrentaría medidas cautelares u otras fórmulas. Organizaciones de derechos humanos reportan excarcelaciones en curso, pero critican la lentitud con que avanza la ley de amnistía.
  cifras_usadas:
  - valor: 319
    unidad: detenidos
    que_es: presos políticos contabilizados en el país por Foro Penal
    localizador:
      fuente: noticia
      ubicacion: párrafo 11
  - valor: '1.500'
    unidad: personas
    que_es: como mínimo («al menos»), personas que, según Rodríguez, han recuperado su libertad por la ley de amnistía
    localizador:
      fuente: noticia
      ubicacion: párrafo 17
  - valor: '9.000'
    unidad: personas
    que_es: personas cuyos casos fueron archivados por la ley de amnistía, según Rodríguez
    localizador:
      fuente: noticia
      ubicacion: párrafo 17
nivel_principal: U
variantes:
  abajo: S
  arriba: null
area: sociedad_datos
contenidos_matematicos:
- probabilidad hipergeométrica y binomial
- inferencia y tamaño muestral
- estadística bayesiana
- diseño de muestreo
tiempo_estimado: 2 sesiones de 90 min
rubrica_rub01:
  total: 24
  por_criterio:
    genuino: 2
    abierta: 2
    decisiones: 2
    realismo: 2
    autenticidad: 2
    contexto: 2
    ciclo: 2
    validacion: 2
    nivel: 2
    autodiferenciacion: 2
    fecundidad: 2
    recursos: 2
rubrica_rub02:
  P: null
  S: null
  U: null
modelo_y_prompt:
  diseñador: claude-sonnet-5-5
  version_prompt: '1.1'
  version_rubrica: '4.0'
```

## 1. Enunciado para estudiantes (nivel principal)

```text enunciado_es
Una organización de verificación de datos quiere comprobar una afirmación oficial en Venezuela: la presidenta encargada, Delcy Rodríguez, sostiene que al menos 1.500 personas han recuperado su libertad gracias a la ley de amnistía y que 9.000 personas tienen sus casos archivados. Foro Penal, que lleva su propio registro, contabiliza 319 detenidos por motivos políticos en el país. Imaginen que el equipo consigue la lista de nombres, pero ubicar a cada persona (familiares, abogados, tribunales) toma tiempo y no siempre hay respuesta, así que no puede revisarlos todos. ¿Cuántos nombres conviene revisar, cómo escogerlos y con qué criterio dirían que la cifra es creíble o no? Pueden pedir información adicional.
```

```text foto_descripcion
Ícono de una lista de nombres con casillas marcadas y una lupa encima.
```

### 1.1 Variante hacia abajo (tramo S2)

Se pide estimar qué proporción de la lista debería revisarse con una regla simple de proporciones y margen de error, sin exigir tratamiento de la no respuesta ni comparación de enfoques; mismo contexto y misma pregunta de fondo.

### 1.2 Variante hacia arriba

No hay.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Afirmación oficial que se quiere verificar | Según la presidenta encargada, al menos 1.500 personas recuperaron la libertad y 9.000 personas tienen sus casos archivados por la ley de amnistía. | de_entrada | P1-MRS | noticia, párrafo 17 |
| R2 | Conteo independiente de detenidos | Foro Penal contabiliza 319 detenidos por motivos políticos en el país. | de_entrada | P1-MRS | noticia, párrafo 11 |
| R3 | Tarjeta sobre cómo se verifica cada nombre | Supuesto del escenario: para cada nombre se intenta confirmar si la persona fue efectivamente excarcelada contactando a familiares, abogados o tribunales. Algunas personas no pueden ser ubicadas y otras entregan información contradictoria. | a_solicitud | P2-RM | supuesto del escenario |
| R4 | Tarjeta sobre los recursos del equipo | Supuesto del escenario: el equipo cuenta con un presupuesto de horas de voluntariado acotado. Si el grupo lo solicita, se fija un tope de verificaciones que pueden hacerse. | a_solicitud | P2-RM | supuesto del escenario |
| R5 | Tarjeta sobre el orden de la lista | Supuesto del escenario: la lista viene ordenada por fecha de excarcelación y por región, y los casos más conocidos por la prensa aparecen primero. | a_solicitud | P2-RM | supuesto del escenario |
| R6 | Tarjeta con información posterior para contrastar el resultado | Los informes periódicos de Foro Penal sobre presos políticos en Venezuela y sobre excarcelaciones permiten contrastar lo que el plan de verificación concluyó con información recopilada por una organización que lleva su propio registro. | a_solicitud | P6-VAL | otra fuente: informes periódicos de Foro Penal sobre presos políticos en Venezuela |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Precisar qué se quiere comprobar: que cada nombre corresponda a una persona efectivamente excarcelada, y qué cuenta como discrepancia. | Definición escrita de unidad, población, discrepancia y pregunta de verificación. | B12 |
| P2-RM Simplificar | Decidir cómo escoger los nombres (aleatorio frente a los más visibles), qué tolerancia de error aceptar, cuántas verificaciones permite el presupuesto y cómo tratar a quienes no se logra ubicar. | Lista de supuestos y de información solicitada (presupuesto, orden de la lista). | B23 |
| P3-MM Matematizar | Modelar la verificación como muestreo de una población finita con proporción desconocida de discrepancias (hipergeométrica, binomial o beta-binomial). | Expresión de la probabilidad de no detectar discrepancias o de la distribución posterior del parámetro. | B34 |
| P4-WM Trabajar | Calcular tamaños de muestra para distintas tolerancias y confianzas, y reglas de decisión (aceptación sin discrepancias, intervalo, probabilidad posterior). | Tabla de tamaños de muestra y probabilidades de error para cada plan. | B45 |
| P5-INT Interpretar | Traducir cada plan a una recomendación concreta sobre cuántos nombres revisar y qué conclusión sacar con cada resultado posible. | Recomendación con tamaño de muestra y criterio de creíble o no creíble expresado en el lenguaje del contexto. | B56 |
| P6-VAL Validar | Contrastar el plan con información posterior de Foro Penal, simular el plan con datos ficticios y probar el peor caso para la no respuesta. | Simulación y análisis de sensibilidad; comparación con los informes posteriores. | B67 |
| P7-EXP Exponer | Presentar a la organización el plan de verificación, la regla de decisión y las limitaciones. | Informe breve con plan, justificación probabilística y advertencias. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- La lista de nombres es completa y corresponde a las 1.500 personas citadas por el gobierno.
- Cada nombre puede clasificarse como confirmado, discrepante o no ubicable.
- La muestra se selecciona al azar, sin guiarse por la visibilidad del caso.
- Se fija de antemano la proporción máxima de discrepancias tolerable y el nivel de confianza.
- La no respuesta se trata con un supuesto explícito (ignorarla o contarla como discrepancia en el peor caso).

### Solución de referencia

1) Fijar N = 1.500 nombres y definir discrepancia. 2) Elegir tolerancia y confianza. 3) Plan A, estimación de proporción: n0 = z²·p(1-p)/e² con p = 0,5, e = 0,05 y z = 1,96, que da 385; con corrección por población finita n = 385/(1 + 384/1.500) ≈ 307. 4) Plan B, aceptación sin discrepancias: si la proporción real de discrepancias fuera de al menos 5 %, la probabilidad de no ver ninguna en n nombres es aproximadamente 0,95^n; para que sea menor que 5 %, n ≈ 59 (algo menos con el cálculo hipergeométrico exacto). 5) Plan C, bayesiano: con previa Beta(1, 1) y x discrepancias en n revisados, la posterior es Beta(1 + x, 1 + n − x); por ejemplo con n = 100 y x = 0, P(θ > 0,05) ≈ 0,006. 6) Tratar la no respuesta: acotar en el peor caso contando los no ubicados como discrepancias. 7) Comparar planes según costo y riesgo, y fijar la regla de decisión antes de revisar.

**Resultado.** Un plan defendible: muestra aleatoria de entre unos 60 nombres (regla de aceptación con cero discrepancias para tolerancia del 5 %) y unos 300 (estimación con margen de más o menos 5 puntos), con regla de decisión fijada de antemano y tratamiento explícito de la no respuesta.

**Rango aceptable.** Tamaño de muestra entre unos 60 y unos 400 nombres según tolerancia, confianza y método; lo esencial es que la muestra sea aleatoria, la regla se fije antes y la no respuesta se trate explícitamente.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Estimación de proporción con margen de error | S2 | Intervalo para una proporción con aproximación normal y corrección por población finita. | n ≈ 307 para margen de más o menos 5 puntos con 95 % de confianza. |
| R2 | Plan de aceptación sin discrepancias | U | Probabilidad hipergeométrica (o binomial) de no observar discrepancias; se elige n para que esa probabilidad sea menor que 0,05 si la proporción real supera 0,05. | n ≈ 59, con regla: una sola discrepancia obliga a ampliar la revisión. |
| R3 | Inferencia bayesiana | U | Beta-binomial: posterior Beta(1 + x, 1 + n − x) y regla de decisión basada en P(θ > 0,05 \| datos). | Con n = 100 y cero discrepancias, P(θ > 0,05) ≈ 0,006; la regla se adapta a los hallazgos. |
| R4 | Muestreo con no respuesta | U | Cotas de peor caso: los no ubicados se cuentan como discrepancias, o se modela la no respuesta con una probabilidad de ubicar a cada persona. | Muestra mayor para igual precisión: n requerido ≈ n / (probabilidad de ubicar), y el intervalo se ensancha según la no respuesta. |

### Modelo inadecuado (RX)

Revisar un diez por ciento fijo de la lista (o los nombres más fáciles de ubicar o más conocidos) y extrapolar al total. Falla porque la precisión depende del tamaño absoluto de la muestra y de la selección aleatoria, no de un porcentaje de la población; una muestra de casos visibles sesga la estimación y subestima las discrepancias.

### Evidencia de validación (independiente del modelo)

Informes posteriores de Foro Penal sobre excarcelaciones y presos políticos, no usados para fijar el tamaño de la muestra, contrastados con lo que el plan concluyó sobre la cifra oficial; además, una simulación del plan con listas ficticias con proporciones conocidas de discrepancias para ver si la regla las detecta.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | La necesidad de verificar la cifra con recursos limitados es real. No se entrega ninguna fórmula de tamaño muestral ni regla de decisión, así que el modelo debe construirse. | — |
| 2 | abierta | 2 | Caben varios diseños defendibles (muestreo aleatorio simple o estratificado, intervalos de confianza, contraste de hipótesis, enfoque bayesiano) y la pregunta no prescribe el método. | — |
| 3 | decisiones | 2 | Hay que fijar un margen de error y un nivel de confianza, decidir cómo tratar la no respuesta y la información contradictoria, y estratificar. Además se puede solicitar información (R3–R6), lo que exige supuestos y decisiones sustantivas. | — |
| 4 | realismo | 2 | Las organizaciones de verificación revisan muestras de este tipo de listas. El escenario es hipotético en el detalle, pero claramente plausible fuera de la escuela. | — |
| 5 | autenticidad | 2 | La afirmación oficial y el conteo de Foro Penal provienen de la prensa y son el núcleo de la tarea: definen la población y la discrepancia que se quiere verificar. | — |
| 6 | contexto | 2 | El contexto condiciona el diseño: la no respuesta, el presupuesto de horas y el orden sesgado de la lista importan. También es necesario para interpretar qué significa que la cifra sea «creíble». | — |
| 7 | ciclo | 2 | Resolverla obliga a comprender la situación, simplificar (definir éxito, tolerancia y estratos), matematizar como problema de muestreo e inferencia, calcular e interpretar un criterio de credibilidad. Ninguna fase viene hecha. | — |
| 8 | validacion | 2 | Existe evidencia independiente, un registro externo y posterior, para contrastar la conclusión del plan. También es posible validarlo por simulación. | — |
| 9 | nivel | 2 | La tarea pide probabilidad e inferencia (tamaño muestral, confianza, sesgo), que corresponden a las herramientas esperables en U. El contexto y el lenguaje son comprensibles y pertinentes para ese nivel. | — |
| 10 | autodiferenciacion | 2 | Se puede entrar con una muestra aleatoria y una proporción simple. La tarea admite soluciones más refinadas: estratificación, ajuste por no respuesta, análisis de potencia o enfoque bayesiano. | — |
| 11 | fecundidad | 2 | Permite comparar diseños y criterios entre grupos. Abre preguntas sobre la diferencia entre 1.500 liberados, 9.000 casos archivados y 319 detenidos, sobre el sesgo de la lista y sobre los límites de la verificación. | — |
| 12 | recursos | 2 | La información de escenario está disponible a solicitud y describe la situación sin entregar el modelo. El tamaño de muestra y el criterio de decisión quedan por construir. | — |
| | **Total** | **24/24** | | |

# ¿Qué presión tendría que aguantar un robot que llegue al fondo de la fosa?

Tarea `2026-11-presion-fosa-robot-submarino` · versión 1 · 2026-11-30 · nivel U · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-11-presion-fosa-robot-submarino
titulo: ¿Qué presión tendría que aguantar un robot que llegue al fondo de la fosa?
estado: verificada
version: 1
fecha: '2026-11-30'
noticia:
  noticia_id: 2026-11-27-dw-un-robot-baja-a-6-000
  medio: Deutsche Welle (español)
  titulo: Un robot baja a 6.000 metros y halla erupciones explosivas que la ciencia daba por imposibles
  fecha: '2026-11-27'
  url: https://www.dw.com/es/un-robot-baja-a-6-000-metros-y-halla-erupciones-explosivas-que-la-ciencia-daba-por-imposibles/a-80080956?maca=spa-rss-sp-cyt-1012-rdf
  resumen_propio: Un equipo científico usó un vehículo submarino controlado a distancia para explorar una gran fosa oceánica y extraer rocas de sus paredes. Entre las muestras hallaron depósitos de origen volcánico explosivo a profundidades donde se creía improbable que ocurriera. Los autores proponen un fluido en estado supercrítico como posible explicación y sugieren que podría estar formándose una nueva zona de hundimiento de placas, aunque falta confirmarlo.
  cifras_usadas:
  - valor: '6.148'
    unidad: metros
    que_es: profundidad a la que se halló el flujo piroclástico, la erupción explosiva más profunda documentada
    localizador:
      fuente: noticia
      ubicacion: párrafo 22
  - valor: '11.000'
    unidad: metros
    que_es: profundidad aproximada del punto más hondo de la fosa (Challenger Deep) bajo el nivel del mar
    localizador:
      fuente: noticia
      ubicacion: párrafo 22
  - valor: '6.500'
    unidad: metros
    que_es: profundidad máxima hasta la que puede descender el robot
    localizador:
      fuente: noticia
      ubicacion: párrafo 23
  - valor: '6.100'
    unidad: metros
    que_es: profundidad aproximada a la que se encontraron las rocas piroclásticas en las paredes de la fosa
    localizador:
      fuente: noticia
      ubicacion: párrafo 27
  - valor: 592
    unidad: atmósferas
    que_es: presión del agua a esa profundidad, según Live Science
    localizador:
      fuente: noticia
      ubicacion: párrafo 29
nivel_principal: U
variantes:
  abajo: S
  arriba: null
area: ciencia_tecnologia
contenidos_matematicos:
- modelos dinámicos continuos (ecuaciones diferenciales simples)
- análisis de sensibilidad
- estimación y órdenes de magnitud
- crítica y comparación de modelos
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
Un equipo científico exploró con un robot submarino una gran fosa oceánica y halló rastros de una erupción explosiva a 6.148 metros de profundidad, algo que se creía muy improbable a esa profundidad. El punto más hondo de la fosa está a unos 11.000 metros, pero el robot solo puede descender hasta 6.500 metros. Otro equipo de ingeniería estudia si conviene construir un vehículo capaz de llegar al fondo de la fosa para buscar depósitos parecidos, y necesita una recomendación fundamentada. ¿Qué presión tendría que resistir ese vehículo, cuánto más exigente es esa condición que la del robot actual y qué tan confiable es su estimación? Pueden pedir información adicional.
```

```text foto_descripcion
Esquema sencillo de una fosa oceánica en corte: una flecha marca hasta dónde llega el robot y otra, mucho más larga, indica el fondo de la fosa.
```

### 1.1 Variante hacia abajo (tramo S2)

Se pide una sola estimación de la presión en el fondo y en el límite del robot, tratando la densidad del agua como constante y pudiendo elegir libremente la herramienta; se omite la comparación de modelos y la sensibilidad se reduce a probar dos valores de densidad. El contexto no cambia.

### 1.2 Variante hacia arriba

No hay.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos iniciales de la situación, ya escritos en el enunciado | La erupción explosiva más profunda documentada se halló a 6.148 metros; el punto más hondo de la fosa está a unos 11.000 metros; el robot puede descender hasta 6.500 metros. | de_entrada | P1-MRS | noticia, párrafos 22 y 23 |
| R2 | Información sobre el agua de mar que el grupo puede solicitar | Supuesto del escenario: el agua de mar no es exactamente uniforme; su densidad depende de la temperatura, la salinidad y la profundidad. El equipo puede tratarla como un valor único o como algo que cambia hacia el fondo; elegir cuál usar y con qué valor es decisión del grupo. | a_solicitud | P2-RM | supuesto del escenario |
| R3 | Práctica de diseño de vehículos submarinos | Supuesto del escenario: los vehículos submarinos de investigación se diseñan para resistir más que la presión máxima prevista; cuánto más es una decisión del equipo de ingeniería y se discute caso a caso. | a_solicitud | P5-INT | supuesto del escenario |
| R4 | Medición de presión informada, para contrastar el modelo después de construirlo | Según Live Science, a la profundidad donde se hallaron las rocas piroclásticas en las paredes de la fosa, unos 6.100 metros, la presión del agua es de 592 atmósferas. | a_solicitud | P6-VAL | noticia, párrafos 27 y 29 |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Reconocer que lo que importa para el vehículo es la presión y no solo la profundidad, y que hay que comparar fondo de fosa con límite del robot actual. | El grupo reformula con sus palabras qué magnitud falta estimar y qué compara. | B12 |
| P2-RM Simplificar | Decidir si la densidad es constante o variable, si se suma la presión atmosférica, qué valor de gravedad usar y qué margen de seguridad pedir. | Lista escrita de supuestos con justificación y, si piden R2, uso explícito de esa información. | B23 |
| P3-MM Matematizar | Expresar la presión como función de la profundidad (relación lineal o ecuación diferencial con densidad dependiente de la presión) y fijar unidades en atmósferas. | Ecuación o gráfico de presión versus profundidad con parámetros nombrados. | B34 |
| P4-WM Trabajar | Calcular presión en el límite del robot y en el fondo, la razón entre ambas y barrer los parámetros inciertos. | Tabla o gráfico con valores y un rango, no un solo número. | B45 |
| P5-INT Interpretar | Traducir el cálculo a una recomendación: presión de diseño con margen y qué significa la diferencia con el robot actual. | Frase con valor, rango y margen elegido, expresada en el contexto del vehículo. | B56 |
| P6-VAL Validar | Contrastar el modelo con la medición informada para unos 6.100 metros y discutir la diferencia; criticar de dónde pudo salir esa cifra. | Comparación numérica entre predicción y valor informado, con una explicación de la discrepancia y una modificación del modelo si corresponde. | B56 |
| P7-EXP Exponer | Defender la recomendación ante el equipo de ingeniería, diciendo qué no se sabe y qué datos mejorarían la estimación. | Informe o exposición con el modelo elegido, el rango y sus límites. | B67 |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- La presión en la superficie del mar es de una atmósfera y se suma a la del agua.
- La densidad del agua de mar es aproximadamente 1.025 kg/m³ en superficie (el grupo la estima o la solicita) y puede aumentar levemente con la presión.
- La gravedad es aproximadamente 9,81 m/s² y se considera constante en toda la columna de agua.
- Una atmósfera equivale a unos 101.325 pascales.
- La fosa se trata como una columna vertical de agua en reposo y el punto más hondo está a la profundidad informada por la noticia.
- El margen de seguridad lo define el grupo y se declara explícitamente.

### Solución de referencia

1) Modelo de presión hidrostática: dp/dz = ρ(p)·g con p(0) = 1 atm. 2) Versión simple con densidad constante ρ = 1.025 kg/m³: p = 1 + ρ·g·h/101.325 atm; en 6.500 m resulta unas 646 atm y en 11.000 m unas 1.093 atm. 3) Versión con compresibilidad: ρ = ρ0·(1 + β·p) con β cercano a 4,5·10⁻¹⁰ Pa⁻¹, que da p = (e^(β·ρ0·g·z) − 1)/β; en 6.500 m unas 656 atm y en 11.000 m unas 1.122 atm. 4) Razón fondo/límite del robot: cerca de 1,7 veces. 5) Sensibilidad: variar ρ entre 1.000 y 1.050 kg/m³ y β entre cero y su valor típico mueve la presión del fondo entre unas 1.065 y 1.125 atm. 6) Margen de seguridad (por ejemplo 25 a 40 %) para fijar la presión de diseño. 7) Contraste con la medición informada: con ρ = 1.000 kg/m³ el modelo da unas 592 atm en 6.100 m, coincidiendo con el valor informado; con agua de mar el modelo da unas 606 a 615 atm, lo que sugiere que la cifra informada es aproximada y no una medición directa.

**Resultado.** La presión en el fondo de la fosa es del orden de 1.100 atmósferas (rango razonable 1.065 a 1.125), cerca de 1,7 veces la que soporta el robot actual en su límite (unas 650 atm); con margen de seguridad el vehículo debería diseñarse para unas 1.400 a 1.600 atmósferas.

**Rango aceptable.** Presión en el fondo entre 1.060 y 1.130 atm; razón fondo/límite entre 1,6 y 1,75; presión de diseño con margen entre 1.300 y 1.700 atm según el margen elegido. Cualquier respuesta que explicite supuestos y muestre sensibilidad es defendible.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Regla empírica de una atmósfera por cada diez metros | S1 | p ≈ 1 + h/10 con h en metros; comparación por razón entre dos profundidades. | Fondo: unas 1.101 atm; límite del robot: unas 651 atm; razón cercana a 1,7. |
| R2 | Presión hidrostática con densidad constante | S2 | p = p0 + ρ·g·h con ρ estimado por el grupo; análisis con dos o tres valores de ρ. | Fondo: unas 1.065 a 1.095 atm según ρ; razón entre 1,65 y 1,7. |
| R3 | Ecuación diferencial con compresibilidad del agua | U | dp/dz = ρ0·(1 + β·p)·g con solución exponencial; comparación con el modelo de densidad constante. | Fondo: unas 1.120 atm; corrección respecto del modelo constante cercana a 2 a 3 %. |
| R4 | Sensibilidad y presión de diseño | U | Barrido de ρ, β, g y margen de seguridad; propagación del rango al valor de diseño y comparación con la medición informada. | Rango de presión del fondo y presión de diseño con margen; discusión de que la cifra informada coincide con densidad de agua dulce. |

### Modelo inadecuado (R5)

Concluir que, como el robot llega a poco más de la mitad de la profundidad del fondo de la fosa, solo se necesita un vehículo poco más del doble de resistente, y fijar la exigencia por la razón de profundidades sin calcular presión ni margen. Falla porque el criterio de diseño es un umbral de resistencia estructural en atmósferas, no una proporción de profundidad, y no incluye la presión atmosférica, el margen de seguridad ni el efecto de la densidad.

### Evidencia de validación (independiente del modelo)

Medición de presión informada por Live Science para unos 6.100 metros (592 atmósferas), entregada solo después de modelar. Permite contrastar la predicción y discutir qué densidad supone esa cifra.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Plantea una necesidad real: una recomendación de ingeniería. No entrega fórmula ni modelo de presión; el grupo debe construirlo. | — |
| 2 | abierta | 2 | La pregunta no prescribe procedimiento. Admite varios modelos defendibles: densidad constante o variable, con o sin presión atmosférica, y distintos márgenes de seguridad. | — |
| 3 | decisiones | 2 | Resolver exige varias decisiones del grupo: suponer la densidad del agua y su variación, decidir el margen de diseño y solicitar información pertinente. | — |
| 4 | realismo | 2 | La exploración de fosas con robots y el diseño de vehículos para mayor profundidad son situaciones reales y plausibles fuera de la escuela. | — |
| 5 | autenticidad | 2 | El hallazgo, los datos de profundidad y la medición de presión provienen de una noticia citada. Son el núcleo de la tarea y su evidencia de contraste. | — |
| 6 | contexto | 2 | El contexto condiciona el modelo: profundidades, propiedades del agua y margen de diseño. También es necesario para interpretar la comparación con el robot y formular la recomendación. | — |
| 7 | ciclo | 2 | Resolver obliga a comprender la situación, simplificar (densidad, presión superficial), matematizar la presión hidrostática y calcular. Luego hay que interpretar la comparación y validar la confiabilidad; ninguna fase la deja hecha el enunciado. | — |
| 8 | validacion | 2 | Existe un dato independiente (592 atm a unos 6.100 m), no usado en la construcción del modelo, contra el cual contrastarlo. | — |
| 9 | nivel | 2 | El contexto es comprensible para estudiantes universitarios. La densidad variable (integración) y el análisis de confiabilidad o sensibilidad corresponden a herramientas y demandas esperables del nivel U. | — |
| 10 | autodiferenciacion | 2 | Se puede entrar con un modelo de densidad constante. El techo es alto: densidad variable con la profundidad, compresibilidad, análisis de sensibilidad y factor de seguridad justificado. | — |
| 11 | fecundidad | 2 | Las decisiones sobre densidad y margen de diseño generan soluciones comparables entre grupos. También abren preguntas sobre límites del modelo y criterios de diseño. | — |
| 12 | recursos | 2 | La información necesaria se entrega a solicitud o se obtiene con una búsqueda simple (densidad del agua de mar, gravedad). Los recursos dejan las elecciones al grupo sin revelar el modelo de presión. | — |
| | **Total** | **24/24** | | |

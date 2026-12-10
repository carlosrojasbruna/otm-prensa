# ¿Cuántos menores habrá en las próximas operaciones?

Tarea `2026-12-menores-proximas-operaciones-retorno` · versión 1 · 2026-12-07 · nivel U · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-menores-proximas-operaciones-retorno
titulo: ¿Cuántos menores habrá en las próximas operaciones?
estado: verificada
version: 1
fecha: '2026-12-07'
noticia:
  noticia_id: 2026-12-07-npr-malaysia-deports-1-450-myanmar-nationals
  medio: NPR
  titulo: Malaysia deports 1,450 Myanmar nationals, including children, despite safety fears
  fecha: '2026-12-07'
  url: https://www.npr.org/2026/12/07/g-s1-157819/malaysia-deports-1-450-myanmar-nationals-including-children-despite-safety-fears
  resumen_propio: Malasia expulsó en una sola operación marítima a 1,450 ciudadanos birmanos, entre ellos menores de edad, pese a las advertencias de organismos internacionales sobre la inseguridad en Birmania. Las autoridades afirman que buscan descongestionar centros de detención y reducir gastos, mientras la ONU y grupos de derechos humanos cuestionan la medida. El primer ministro detalló un plan de retornos para diciembre que combina traslados por mar y por aire, y ya suman 10,476 personas devueltas este año.
  cifras_usadas:
  - valor: 1,450
    unidad: personas
    que_es: ciudadanos birmanos deportados en la operación del lunes
    localizador:
      fuente: noticia
      ubicacion: párrafo 79
  - valor: 1,265
    unidad: hombres
    que_es: deportados que son hombres
    localizador:
      fuente: noticia
      ubicacion: párrafo 81
  - valor: 152
    unidad: mujeres
    que_es: deportadas que son mujeres
    localizador:
      fuente: noticia
      ubicacion: párrafo 81
  - valor: 26
    unidad: niños
    que_es: deportados varones de entre 13 y 17 años
    localizador:
      fuente: noticia
      ubicacion: párrafo 81
  - valor: 7
    unidad: niñas
    que_es: deportadas de entre 13 y 17 años
    localizador:
      fuente: noticia
      ubicacion: párrafo 81
  - valor: 14
    unidad: depósitos de detención
    que_es: centros de detención migratoria de donde salieron los deportados
    localizador:
      fuente: noticia
      ubicacion: párrafo 81
  - valor: 6,803
    unidad: personas
    que_es: birmanos que Malasia planeaba repatriar en diciembre
    localizador:
      fuente: noticia
      ubicacion: párrafo 86
  - valor: 1,500
    unidad: personas
    que_es: repatriados previstos por mar en diciembre
    localizador:
      fuente: noticia
      ubicacion: párrafo 86
  - valor: 5,303
    unidad: personas
    que_es: repatriados previstos por aire en diciembre
    localizador:
      fuente: noticia
      ubicacion: párrafo 86
nivel_principal: U
variantes:
  abajo: S
  arriba: null
area: sociedad_datos
contenidos_matematicos:
- inferencia sobre proporciones
- distribución binomial
- intervalos de confianza
- estimación bayesiana
- sobredispersión y sesgo de muestreo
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
Una organización de protección de la infancia debe preparar equipos de acompañamiento para las repatriaciones de diciembre hacia Birmania. En la operación por mar del lunes, Malasia expulsó a 1.450 personas: 1.265 hombres, 152 mujeres, 26 niños y 7 niñas, todos ellos adolescentes, que salieron de 14 depósitos de detención. Para diciembre, las autoridades planeaban devolver a 6.803 personas: 1.500 por mar y 5.303 por aire. La organización solo puede contratar personal para atender a un número limitado de menores y debe decidir cuántas personas contratar, sabiendo que lo ocurrido en una sola operación puede no repetirse. ¿Cuántos menores deberían prever para diciembre y con qué margen de error? ¿Qué tan confiable es esa estimación? Pueden pedir información adicional.
```

```text foto_descripcion
Gráfico de barras sencillo con cuatro categorías (hombres, mujeres, niños, niñas) y una barra muy pequeña para las dos últimas; sin personas identificables.
```

### 1.1 Variante hacia abajo (tramo S)

Se pide una sola estimación puntual del número de menores esperados, con un supuesto acordado en el grupo (diciembre se parecerá al lunes) y sin intervalos formales; la validación consiste en discutir si la cifra es razonable frente al tamaño del plan y en dar un rango intuitivo.

### 1.2 Variante hacia arriba

No hay.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de partida de la situación, tal como aparecen en el enunciado | Operación por mar del lunes: 1.450 personas, de ellas 1.265 hombres, 152 mujeres, 26 niños y 7 niñas adolescentes, con salida desde 14 depósitos de detención. Plan de diciembre: 6.803 personas, 1.500 por mar y 5.303 por aire. | de_entrada | P1-MRS | noticia, párrafos 79, 81 y 86 |
| R2 | Información sobre qué cuenta el desglose publicado | Supuesto del escenario: el desglose publicado identifica solo a adolescentes como menores; no se sabe si entre las personas trasladadas había niños o niñas más pequeños que no fueron contados aparte. | a_solicitud | P2-RM | supuesto del escenario |
| R3 | Información sobre el origen de las personas trasladadas | Supuesto del escenario: las personas salieron desde varios depósitos distintos y la composición por sexo y edad puede cambiar de uno a otro; no existe desglose por depósito. | a_solicitud | P3-MM | supuesto del escenario |
| R4 | Información sobre el tipo de traslado | Supuesto del escenario: el tipo de traslado (mar o aire) podría relacionarse con quiénes son trasladados; no hay datos publicados que permitan comprobarlo. | a_solicitud | P2-RM | supuesto del escenario |
| R5 | Posibilidad de contrastar con una operación posterior | Supuesto del escenario: una vez realizada una operación posterior de diciembre, la autoridad o un organismo de la ONU podría publicar su desglose por sexo y edad, y la organización lo recibiría para comparar con su estimación. | a_solicitud | P6-VAL | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Notar que los datos describen solo una operación y solo a adolescentes, que el plan de diciembre es mucho mayor y que se pide un número y un margen, no una cifra exacta. | Reformulación escrita del problema: qué se estima, para qué población y con qué datos. | B12 |
| P2-RM Simplificar | Decidir qué categorías se agrupan como menores, si diciembre se parecerá al lunes, si mar y aire se tratan igual y cómo considerar a posibles menores más pequeños no contados. | Lista de supuestos jerarquizados y preguntas hechas a la organización (R2, R3, R4). | B23 |
| P3-MM Matematizar | Representar el número de menores como una variable aleatoria (binomial o beta-binomial) con una proporción desconocida estimada con la operación del lunes. | Definición explícita de la variable, de la proporción y de la distribución elegida. | B34 |
| P4-WM Trabajar | Estimar la proporción, escalar al total del plan, construir un intervalo para la proporción y otro predictivo para el número de menores, y probar proporciones alternativas. | Cálculos con valor central, intervalo y tabla de sensibilidad según proporción distinta para mar y aire. | B45 |
| P5-INT Interpretar | Traducir el intervalo a una decisión de dotación de personal: qué cifra prever, si se cubre el extremo alto del rango y qué se hace con la incertidumbre sobre menores más pequeños. | Recomendación con una cifra de planificación y su justificación en palabras. | B56 |
| P6-VAL Validar | Comparar con el desglose de una operación posterior (R5), que no se usó para construir el modelo, y examinar si cae dentro del intervalo; discutir sesgos de una sola operación. | Contraste escrito entre la estimación y el desglose posterior; revisión del modelo si queda fuera del intervalo. | B67 |
| P7-EXP Exponer | Presentar la recomendación a la organización con su margen y las advertencias sobre extrapolar una sola operación. | Informe breve con valor esperado, intervalo, supuestos y límites. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- La composición por edad de diciembre se parece a la del lunes, o bien se declara otra proporción justificada.
- Se considera menor a todo adolescente del desglose; se declara un supuesto sobre posibles menores más pequeños no contados.
- Las personas de una operación pueden ser tratadas como independientes entre sí, o se modela la dependencia entre personas del mismo depósito.
- El total de diciembre es el planeado (6.803); se declara si hay retrasos o cambios en el volumen.
- Mar y aire tienen igual proporción de menores, o se prueban proporciones distintas.

### Solución de referencia

1) Menores identificados en la operación del lunes: 26 + 7 = 33, es decir una proporción de 33/1.450 ≈ 0,0228 (2,28 %). 2) Escalar al plan: 6.803 × 0,0228 ≈ 155 menores esperados. 3) Intervalo de confianza del 95 % para la proporción (Wilson): aproximadamente 1,6 % a 3,2 %, lo que da unos 110 a 216 menores. 4) Con la proporción fija, la binomial da una desviación de unos 12 menores (rango aproximado 131–179); el intervalo anterior, que incluye la incertidumbre de la proporción, es más amplio. 5) Enfoque bayesiano con previa uniforme: posterior Beta(34, 1.418), media ≈ 0,0234, esperado ≈ 159 menores. 6) Por sobredispersión (depósitos distintos) el intervalo real es más ancho, y los menores más pequeños no contados lo desplazan hacia arriba. 7) Sensibilidad: si la proporción de mar y de aire difiere, el total cambia de forma lineal en la proporción de aire, que pesa más (5.303 de 6.803).

**Resultado.** Prever en torno a 155 menores (adolescentes) para el plan de diciembre, con un margen razonable entre unos 110 y unos 216; para planificar personal conviene considerar el extremo alto del rango y un margen adicional por menores más pequeños no contados y por la dispersión entre depósitos.

**Rango aceptable.** Valor central entre 150 y 160 menores; intervalo que debe cubrir al menos de 130 a 180 y puede llegar a unos 110–216 o más si el modelo incluye sobredispersión.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Regla de tres con la proporción del lunes | S1 | Proporción 33/1.450 aplicada al total de 6.803. | Unos 155 menores, sin margen de error. |
| R2 | Binomial con intervalo de confianza | S2 | El número de menores sigue una binomial con n = 6.803 y proporción estimada; intervalo de confianza para la proporción (Wald o Wilson) y rango predictivo. | Valor central 155 y rango aproximado de 110 a 216 menores. |
| R3 | Estimación bayesiana beta-binomial | U | Previa Beta sobre la proporción, actualización con 33 de 1.450 y distribución predictiva beta-binomial para diciembre. | Media cercana a 159 menores e intervalo creíble parecido al de Wilson, sensible a la previa elegida. |
| R4 | Modelo con sobredispersión y estratos mar/aire | U | Beta-binomial con correlación intra-depósito y proporciones distintas para mar y aire; sensibilidad a la proporción en la parte aérea. | Intervalo más ancho que el binomial simple; el total depende sobre todo de la proporción de menores en la parte aérea del plan. |

### Modelo inadecuado (RX)

Repetir el conteo absoluto del lunes (33 adolescentes) como cifra para diciembre ignora que el plan de diciembre es unas 4,7 veces mayor que la operación del lunes; subestima la dotación necesaria y no entrega ningún margen de error.

### Evidencia de validación (independiente del modelo)

El desglose por sexo y edad de una operación posterior de diciembre, cuando se publique, es un dato independiente que no se usa para construir el modelo: se compara el número observado de adolescentes (escalado al tamaño de esa operación) con el intervalo predicho. Si cae fuera, se revisan los supuestos de proporción constante, de independencia y de igualdad entre mar y aire.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Plantea una necesidad real de planificación: cuánto personal contratar. No entrega ninguna regla ni modelo; pedir un «margen de error» fija la forma de la respuesta, no el procedimiento. | — |
| 2 | abierta | 2 | La pregunta no prescribe método. Admite varios modelos defendibles: proporción simple, intervalo de confianza, escenarios por mar y aire, o enfoques bayesianos. | — |
| 3 | decisiones | 2 | Resolver exige varios supuestos: si la operación del lunes es representativa, si importa el tipo de traslado o la definición de menor. También permite solicitar información adicional. | — |
| 4 | realismo | 2 | Las repatriaciones desde Malasia y la planificación de una ONG de infancia son situaciones claramente plausibles fuera de la escuela. | — |
| 5 | autenticidad | 2 | El tema y las cifras de un hecho concreto son el núcleo de la tarea y no fueron creados para enseñar. La tarea no cita la fuente, pero el detalle de los datos identifica un componente extraescolar. | — |
| 6 | contexto | 2 | El contexto condiciona decisiones de modelación: definición de menor, depósitos y tipo de traslado. También es necesario para interpretar el resultado en términos de contratación y para juzgar su confiabilidad. | — |
| 7 | ciclo | 2 | Responder obliga a comprender la situación, suponer representatividad, matematizar una proporción con incertidumbre y calcular. Luego hay que interpretar para la contratación y juzgar la confiabilidad; ninguna fase viene hecha. | — |
| 8 | validacion | 2 | Existe evidencia independiente accesible, un caso nuevo con datos posteriores, para contrastar la estimación. | — |
| 9 | nivel | 2 | Para el nivel U, estimar una proporción con incertidumbre y discutir el sesgo muestral usa probabilidad y estadística esperables. El contexto es comprensible y pertinente. | — |
| 10 | autodiferenciacion | 2 | Hay un piso accesible: escalar la proporción 33/1.450 a 6.803. El techo es alto: intervalos de confianza, efectos de conglomerado por depósito, escenarios mar/aire y análisis de sensibilidad. | — |
| 11 | fecundidad | 2 | Los supuestos y resultados abren preguntas sobre representatividad, definiciones y límites de una sola muestra. También permiten comparar estimaciones entre grupos. | — |
| 12 | recursos | 2 | Los datos están en el enunciado y la información adicional (R2–R5) se entrega a solicitud. Esa información señala incertidumbres del escenario sin revelar el modelo ni la forma de calcular el margen. | — |
| | **Total** | **24/24** | | |

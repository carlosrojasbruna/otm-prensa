# Un equipo para vigilar a los contactos

Tarea `2026-12-equipo-seguimiento-contactos` · versión 1 · 2026-12-21 · nivel P · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-equipo-seguimiento-contactos
titulo: Un equipo para vigilar a los contactos
estado: verificada
version: 1
fecha: '2026-12-21'
noticia:
  noticia_id: 2026-12-21-dw-detectan-en-china-tres-casos-de
  medio: Deutsche Welle (español)
  titulo: Detectan en China tres casos de coronavirus MERS, incluido uno mortal
  fecha: '2026-12-21'
  url: https://www.dw.com/es/detectan-en-china-tres-casos-de-coronavirus-mers-incluido-uno-mortal/a-80270466?maca=spa-rss-sp-cyt-1012-rdf
  resumen_propio: Tres personas en Urumqi, China, dieron positivo por MERS, y una de ellas murió; la OMS informó del hallazgo, que por ahora no tiene origen claro ni contagios secundarios. Los camellos, reservorio conocido, siguen bajo sospecha, y la agencia pidió datos sobre dromedarios y bactrianos.
  cifras_usadas:
  - valor: 14 días
    unidad: días
    que_es: periodo previo a los síntomas sin viajes fuera de Urumqi
    localizador:
      fuente: noticia
      ubicacion: párrafo 5
  - valor: 367
    unidad: contactos estrechos
    que_es: contactos estrechos rastreados hasta el momento
    localizador:
      fuente: noticia
      ubicacion: párrafo 11
nivel_principal: P
variantes:
  abajo: null
  arriba: S
area: salud
contenidos_matematicos:
- multiplicación y división
- proporcionalidad directa
- estimación
- unidades de tiempo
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
En Urumqi, una ciudad de China, se detectaron casos de MERS. Los equipos de salud buscan a las personas que estuvieron cerca de los enfermos para vigilar si se contagiaron. Hasta ahora han rastreado 367 contactos estrechos. Imaginen que ustedes organizan el equipo que llamará por teléfono a cada contacto todos los días para preguntar cómo se siente. La noticia cuenta que, antes de enfermar, los pacientes pasaron 14 días sin viajar fuera de Urumqi; ustedes deciden si ese dato les sirve para su plan. Su jefa les pide una propuesta: ¿cuántas personas necesita el equipo de llamadas y cómo conviene organizarlo para que nadie quede sin control? Expliquen qué decidieron suponer y por qué. Pueden pedir información adicional.
```

```text foto_descripcion
Ícono de un teléfono con auricular junto a una lista de nombres, sin números.
```

### 1.1 Variante hacia abajo

No hay.

### 1.2 Variante hacia arriba (tramo S1)

Se pide comparar dos escenarios (llamadas cortas frente a llamadas largas, con reintentos para quienes no contestan), expresar el número de personas como función del tiempo por llamada y analizar qué pasa si se agregan más contactos nuevos cada día.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Contactos rastreados | Hasta el momento se han rastreado 367 contactos estrechos. | de_entrada | P1-MRS | noticia, párrafo 11 |
| R2 | Periodo previo sin viajes | Los pacientes pasaron 14 días sin viajar fuera de Urumqi antes de sus síntomas. | de_entrada | P1-MRS | noticia, párrafo 5 |
| R3 | Cómo es una llamada de control | Supuesto del escenario: cada llamada consiste en preguntar por fiebre, tos y dificultad para respirar y anotar las respuestas; si alguien no contesta, se vuelve a intentar más tarde. | a_solicitud | P2-RM | supuesto del escenario |
| R4 | Condiciones de trabajo del equipo | Supuesto del escenario: cada integrante trabaja una jornada normal de oficina, con pausas, y en ese tiempo solo atiende llamadas de control. | a_solicitud | P2-RM | supuesto del escenario |
| R5 | Posibilidad de practicar | Supuesto del escenario: el equipo puede practicar una llamada simulada entre compañeros y medir cuánto dura. | a_solicitud | P6-VAL | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Entender que hay que contactar a todos cada día y que el periodo de vigilancia es una decisión por justificar; decidir si el dato de los días sin viajar sirve para elegirlo. | El grupo explica con sus palabras qué debe hacer el equipo cada día y por cuánto tiempo. | B12 |
| P2-RM Simplificar | Estimar cuánto dura una llamada y cuántas horas útiles tiene una jornada; decidir cuántos días se vigila y cómo se tratan los reintentos. | Lista escrita de supuestos con valores elegidos y justificados; solicitud de las tarjetas de condiciones de trabajo. | B23 |
| P3-MM Matematizar | Convertir el tiempo por llamada y la jornada en llamadas por persona al día, y relacionar con los contactos para obtener personas necesarias. | Expresión o esquema del tipo 'llamadas por día divididas por llamadas por persona'. | B34 |
| P4-WM Trabajar | Calcular llamadas por persona, personas por día y, si corresponde, llamadas totales y jornadas-persona del periodo. | Tabla o cuenta con redondeo hacia arriba del número de personas. | B45 |
| P5-INT Interpretar | Interpretar el resultado como una propuesta de dotación y decidir cómo redondear (no se puede contratar media persona) y cómo repartir contactos. | Frase con el número de personas y el reparto de contactos por persona. | B56 |
| P6-VAL Validar | Probar la estimación con una llamada simulada cronometrada y revisar si el total de llamadas cabe en la jornada; ver cómo cambia el resultado con otros tiempos. | Comparación entre el tiempo estimado y el medido; segundo cálculo con otro valor. | B67 |
| P7-EXP Exponer | Presentar a la jefa un plan con el número de personas, los supuestos y un rango según el tiempo por llamada. | Informe breve con tabla de escenarios y recomendación. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Cada contacto recibe una llamada de control cada día.
- El tiempo promedio por llamada se estima (por ejemplo entre cinco y quince minutos).
- La jornada tiene un número de horas efectivas para llamar, menor que el horario total.
- El periodo de vigilancia lo elige el grupo (por ejemplo catorce días, apoyándose en el dato de la noticia).
- Todos los contactos tienen teléfono y los reintentos agregan una parte pequeña de trabajo.

### Solución de referencia

1) Elegir tiempo por llamada, por ejemplo diez minutos. 2) Elegir horas efectivas de llamadas por jornada, por ejemplo seis. 3) Llamadas por persona al día: seis por hora por seis horas, treinta y seis. 4) Personas necesarias: 367 dividido por 36, cerca de 10,2, se redondea hacia arriba a 11. 5) Llamadas totales en 14 días: 367 por 14, es decir 5.138; jornadas-persona: 11 por 14, es decir 154. 6) Repetir con tiempos distintos y con reintentos. 7) Extensiones: ¿qué pasa si aparecen más contactos cada día? ¿Y si algunos dejan de ser vigilados tras el periodo? ¿Y en otra ciudad?

**Resultado.** Con diez minutos por llamada y seis horas efectivas de llamadas, se necesitan 11 personas por día (cerca de 5.138 llamadas en catorce días).

**Rango aceptable.** Entre 6 personas (llamadas de cinco minutos) y 16 personas (llamadas de quince minutos); con reintentos pueden subir una o dos personas. Cualquier valor es válido si sus supuestos están explícitos y la cuenta es coherente.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Llamadas por persona y división | P | Contactos divididos por llamadas que hace una persona en una jornada, con redondeo hacia arriba. | 11 personas con diez minutos por llamada y seis horas efectivas. |
| R2 | Ensayo y error con tabla | P | Tabla que suma personas hasta cubrir los contactos, usando las llamadas por persona al día. | Con diez personas cubren 360 llamadas y no alcanza; con once cubren 396 y sí alcanza. |
| R3 | Tres escenarios de tiempo por llamada | P | Repetir el cálculo con llamadas cortas, medianas y largas para dar un rango. | Cerca de 6, 11 y 16 personas respectivamente (cinco, diez y quince minutos). |
| R4 | Fórmula con reintentos | S1 | N igual al redondeo hacia arriba de contactos por tiempo por llamada dividido entre minutos de jornada, con un porcentaje de reintentos y análisis de sensibilidad. | Con veinte por ciento de reintentos, cerca de 13 personas para diez minutos por llamada. |

### Modelo inadecuado (RX: dividir los 367 contactos entre los 14 días para saber cuántos contactos llamar cada día, y calcular el equipo con ese número (cerca de 26 llamadas diarias).)

Reparte los contactos entre los días como si cada uno se llamara una sola vez, pero el seguimiento exige llamar a todos los contactos cada día; subestima enormemente las llamadas diarias y deja a la mayoría sin control.

### Evidencia de validación (independiente del modelo)

El grupo realiza una llamada simulada entre compañeros y la cronometra (medición independiente del modelo), y compara el tiempo real con el tiempo por llamada que había supuesto; además comprueba que las llamadas diarias de su plan caben en la jornada de cada persona. Si el tiempo medido difiere, recalcula y discute el cambio.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Se plantea una necesidad real: dimensionar y organizar un equipo. No se entrega ninguna regla ni relación entre llamadas, tiempo y personas. | — |
| 2 | abierta | 2 | La pregunta no prescribe procedimiento. Caben varias organizaciones defendibles (turnos, reintentos, holguras) y varios modelos de capacidad. | — |
| 3 | decisiones | 2 | Hay que estimar o medir la duración de cada llamada, suponer la jornada y los reintentos, y seleccionar información descartando o usando el dato de 14 días. Todo eso son decisiones de modelación sustantivas. | — |
| 4 | realismo | 2 | El seguimiento telefónico de contactos ante un brote es una práctica real de salud pública. La situación es claramente plausible fuera de la escuela. | — |
| 5 | autenticidad | 2 | El tema y los datos provienen de una noticia declarada. La cifra de 367 contactos es el núcleo cuantitativo del problema, de modo que el componente auténtico está integrado de manera sustantiva. | — |
| 6 | contexto | 2 | El contexto condiciona las decisiones: llamada diaria, contenido de la llamada, reintentos si no contestan y jornada laboral. También es necesario para interpretar si la propuesta deja a alguien sin control. | — |
| 7 | ciclo | 2 | Para responder hay que recorrer todo el ciclo: comprender la situación, simplificar (duración, reintentos, jornada), matematizar y calcular la capacidad, y luego interpretar y juzgar si la organización cubre a todos. El enunciado no deja hecha ninguna fase. | — |
| 8 | validacion | 2 | El plan puede contrastarse con mediciones accesibles: simular una tanda de llamadas con reintentos para probar la capacidad supuesta. También puede contrastarse con la restricción del contexto de cubrir a los 367 contactos cada día dentro de la jornada. | — |
| 9 | nivel | 2 | El contexto y el lenguaje son comprensibles para 10–12 años. La matemática requerida (operatoria, proporcionalidad, unidades de tiempo, estimación) está entre las herramientas esperables del nivel P. | — |
| 10 | autodiferenciacion | 2 | Se puede entrar con una cuenta elemental de minutos por llamada y llamadas por persona. La tarea misma admite soluciones más sofisticadas, que incorporan reintentos, pausas, turnos y holguras. | — |
| 11 | fecundidad | 2 | Las propuestas con supuestos distintos pueden compararse. Además se abren preguntas sustantivas: qué pasa si aumentan los contactos («hasta ahora») y cuántos días dura la vigilancia. | — |
| 12 | recursos | 2 | La información necesaria se entrega, se solicita o se mide (duración de la llamada, jornada) con medios al alcance del nivel. Ningún recurso revela la relación de cálculo, y la imagen no aporta números. | — |
| | **Total** | **24/24** | | |

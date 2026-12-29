# ¿Evacuar toda la ciudad o esperar un día más?

Tarea `2026-12-evacuar-alberdi-o-esperar` · versión 1 · 2026-12-28 · nivel U · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-evacuar-alberdi-o-esperar
titulo: ¿Evacuar toda la ciudad o esperar un día más?
estado: verificada
version: 1
fecha: '2026-12-28'
noticia:
  noticia_id: 2026-12-28-cooperativa-muertos-por-inundaciones-en-paraguay-ya
  medio: Radio Cooperativa
  titulo: Muertos por inundaciones en Paraguay ya suman al menos 30
  fecha: '2026-12-28'
  url: https://www.cooperativa.cl/noticias/mundo/paraguay/muertos-por-inundaciones-en-paraguay-ya-suman-al-menos-30/2026-12-28/162826.html
  resumen_propio: Las lluvias intensas y la crecida del río Paraguay, asociadas a El Niño, ya dejan al menos 30 fallecidos en el país. En Asunción el río superó su marca histórica previa de 1983, anegando barrios ribereños y obligando a desplazar a decenas de miles de vecinos. Las autoridades también ordenaron una evacuación preventiva y voluntaria de Alberdi por el riesgo de quedar aislada.
  cifras_usadas:
  - valor: 30
    unidad: personas fallecidas
    que_es: Muertos por las inundaciones y lluvias en Paraguay
    localizador:
      fuente: noticia
      ubicacion: párrafo 78
  - valor: 10,55
    unidad: metros
    que_es: Nivel del río Paraguay en la ciudad de Alberdi
    localizador:
      fuente: noticia
      ubicacion: párrafo 84
  - valor: '7.536'
    unidad: habitantes
    que_es: Población de Alberdi, cuya evacuación preventiva y voluntaria se ordenó
    localizador:
      fuente: noticia
      ubicacion: párrafo 85
nivel_principal: U
variantes:
  abajo: S
  arriba: null
area: medio_ambiente
contenidos_matematicos:
- probabilidad y distribución normal
- esperanza y decisión bajo incertidumbre
- modelos dinámicos discretos
- sensibilidad de parámetros
tiempo_estimado: 2 sesiones de 90 min
rubrica_rub01:
  total: 23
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
    recursos: 1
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
En Paraguay, las lluvias intensas y la crecida del río Paraguay ya dejan al menos 30 personas fallecidas. En Alberdi, una ciudad de 7.536 habitantes, el río marca 10,55 metros y las autoridades ordenaron una evacuación preventiva y voluntaria, porque la ciudad podría quedar aislada. Evacuar tiene costos: traslados, albergues, días sin trabajar y la desconfianza de la gente si la crecida no llega a lo temido. No evacuar, en cambio, puede costar vidas. Ustedes asesoran a la autoridad local. ¿Cómo decidirían, con la información que haya, si la evacuación de toda la ciudad se justifica, y en qué condiciones convendría evacuar solo una parte o esperar antes de decidir? Pueden pedir información adicional.
```

```text foto_descripcion
Ícono de un río que sube junto a casas bajas de una ciudad, con una flecha que señala un camino de salida hacia terreno alto.
```

### 1.1 Variante hacia abajo (tramo S)

Se entrega como dato que la decisión se toma entre dos escenarios (la crecida llega a las zonas bajas o no) y la pregunta pide comparar los costos de evacuar y de no evacuar en cada uno, sin modelar la evolución del nivel del río ni la probabilidad.

### 1.2 Variante hacia arriba

No hay.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de Alberdi y de la crecida que los estudiantes reciben de entrada | Alberdi tiene 7.536 habitantes y el río Paraguay marca 10,55 metros en la ciudad. Hasta ahora hay al menos 30 personas fallecidas por las inundaciones en el país. | de_entrada | P1-MRS | noticia, párrafo 78; noticia, párrafo 84; noticia, párrafo 85 |
| R2 | Tendencia reciente del río y pronóstico | Supuesto del escenario: el río ha subido de manera sostenida en los últimos días y los pronósticos no descartan que siga subiendo, pero nadie sabe con certeza cuánto más ni cuándo se detendrá. Las subidas diarias no son siempre iguales. | a_solicitud | P2-RM | supuesto del escenario |
| R3 | Descripción de la geografía de Alberdi | Supuesto del escenario: las calles y viviendas cercanas a la ribera son más bajas y concentran a una parte de los habitantes. Las zonas altas no se inundarían con una crecida algo mayor, pero podrían quedar sin acceso si los caminos se anegan. | a_solicitud | P2-RM | supuesto del escenario |
| R4 | Consecuencias de cada decisión | Supuesto del escenario: evacuar a la gente implica costos de traslado y albergue, y una evacuación que resulta innecesaria reduce la disposición a obedecer una orden futura. No evacuar y que el agua llegue a las viviendas bajas puede significar pérdidas humanas y materiales graves e irreversibles. | a_solicitud | P3-MM | supuesto del escenario |
| R5 | Información posterior a la decisión | Supuesto del escenario: pasados algunos días se informa hasta qué nivel llegó finalmente el río en la ciudad, si alcanzó las viviendas de las zonas bajas y cuántas familias resultaron afectadas. | a_solicitud | P6-VAL | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Identificar qué se decide (evacuar todo, parte o esperar), quién decide y qué está en riesgo; distinguir la situación de Alberdi de la de otras ciudades. | Reformulación del problema como decisión con costos y riesgos; lista de datos que faltan (cota crítica, evolución del nivel, costos). | B12 |
| P2-RM Simplificar | Simplificar: elegir qué es incierto (el nivel máximo del río), definir un evento crítico, decidir si se evacúa a todos o por zonas y fijar un horizonte de tiempo. | Lista de supuestos escrita (cota crítica, fracción en zona baja, horizonte, costos relativos) y solicitud de tarjetas con información. | B23 |
| P3-MM Matematizar | Matematizar el nivel del río como variable aleatoria o caminata con deriva y construir la función de costo esperado de cada decisión. | Expresiones de costo esperado, umbral de probabilidad o árbol de decisión con probabilidades y pérdidas simbólicas. | B34 |
| P4-WM Trabajar | Calcular la probabilidad de superar la cota crítica, comparar costos esperados, hallar el umbral de decisión y explorar parámetros (deriva, dispersión, cociente de costos). | Cálculos o simulación, tabla de sensibilidad del umbral frente a los parámetros. | B45 |
| P5-INT Interpretar | Traducir el resultado a una recomendación concreta (evacuar todo, solo zonas bajas, esperar un día) y explicitar bajo qué condiciones cambia. | Recomendación redactada con condiciones y con los valores de parámetros que la sostienen. | B56 |
| P6-VAL Validar | Contrastar la recomendación con lo que ocurrió después, discutir si los costos y la distribución del nivel eran razonables y qué ajustar. | Comparación entre nivel y daños realmente ocurridos y la predicción del modelo; lista de límites (falta de datos históricos, costos subjetivos). | B67 |
| P7-EXP Exponer | Presentar a la autoridad una regla de decisión simple con sus condiciones y su incertidumbre, sin ocultar los supuestos. | Informe o exposición con regla de decisión, gráfico del umbral y advertencias. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Cota crítica del nivel del río a partir de la cual se inundan las zonas pobladas, que los estudiantes deben estimar o pedir
- Comportamiento del nivel del río en los próximos días (deriva y dispersión de las subidas diarias)
- Fracción de la población de Alberdi que vive en la zona baja
- Costo relativo por persona de evacuar innecesariamente frente a la pérdida por no evacuar cuando el agua llega
- Los niveles de estaciones distintas no son comparables entre sí sin conocer su cero de referencia

### Solución de referencia

1) Definir el evento A: el nivel máximo del río en el horizonte T supera la cota crítica hc de las zonas pobladas. 2) Modelar el nivel como h(T)=10,55+mu·T+sigma·raíz(T)·Z con Z normal estándar (o como caminata aleatoria con deriva simulada); probabilidad p=1−Φ((hc−10,55−mu·T)/(sigma·raíz(T))). 3) Sea N=7.536 la población, f la fracción en zona baja, c el costo por persona evacuada y L la pérdida esperada por persona no evacuada si ocurre A. Evacuar a todos cuesta N·c. No evacuar a nadie cuesta p·f·N·L. Evacuar solo la zona baja cuesta f·N·c más el costo del aislamiento de las zonas altas. 4) Regla de umbral: evacuar la zona baja si p>c/L. 5) Opción de esperar un día: comparar el costo de decidir hoy con el costo esperado de decidir mañana con información actualizada (valor de la información), considerando que la ventana de evacuación puede cerrarse. 6) Sensibilidad del umbral frente a mu, sigma, hc y c/L. 7) Recomendar con condiciones y contrastar con el resultado posterior.

**Resultado.** No hay un número único: la respuesta es una regla de decisión por umbral. Por ejemplo, si evacuar cuesta una veintena de veces menos que la pérdida evitada (c/L = 0,05), conviene evacuar la zona baja cuando p supere 0,05; evacuar a toda la ciudad solo se justifica si el aislamiento de la zona alta tiene un costo comparable. Con una deriva positiva sostenida y una cota crítica cercana al nivel actual, p resulta alta y la evacuación preventiva se justifica; si la deriva es nula o negativa, puede convenir esperar, si la cota crítica está lejos y la ventana de evacuación sigue abierta.

**Rango aceptable.** Umbral p* razonable entre 0,02 y 0,30 según el cociente costo/pérdida. Son defendibles: evacuar todo, evacuar la zona baja y esperar con monitoreo, siempre que se justifique con los supuestos y se muestre su sensibilidad.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Umbral de probabilidad por pérdida esperada | U | Variable aleatoria normal para el nivel máximo; evacuar si p·L>c; umbral p*=c/L con análisis de sensibilidad. | Regla: evacuar la zona baja si p supera c/L; p estimado a partir de deriva y dispersión supuestas. |
| R2 | Árbol de decisión con espera | U | Árbol de dos etapas (hoy o mañana) con probabilidades condicionales y valor esperado de la información. | Esperar solo conviene si la información de mañana cambia la decisión con probabilidad suficiente y la ventana de evacuación sigue abierta. |
| R3 | Simulación de caminata aleatoria con deriva | U | Modelo dinámico discreto h(t+1)=h(t)+mu+sigma·epsilon(t), simulado muchas veces para estimar p y el costo esperado de cada política. | Distribución simulada del nivel máximo y costo medio de cada política; p aproximado con intervalo de variación. |
| R4 | Margen de seguridad con proyección lineal | S2 | Proyección lineal del nivel con la tasa media de subida reciente y comparación con la cota crítica más un margen. | Evacuar si el nivel proyectado más el margen supera la cota crítica; sin cuantificar la incertidumbre. |
| R5 | Comparación de escenarios sin probabilidad | S1 | Dos escenarios (llega o no llega a la zona baja) con costos de cada decisión y regla del peor caso. | Evacuar si la pérdida del peor caso es mucho mayor que el costo de evacuar; no distingue entre mucho o poco probable. |

### Modelo inadecuado (RX)

Comparar directamente los 10,55 metros de Alberdi con el nivel récord de Asunción y concluir que Alberdi está en peor situación. Falla porque las lecturas de estaciones distintas tienen ceros de referencia diferentes y no miden la misma altura sobre el terreno; lo que importa es la distancia entre el nivel y la cota crítica local, no el valor absoluto.

### Evidencia de validación (independiente del modelo)

Después de decidir, se contrasta con la información posterior de la tarjeta R5: el nivel máximo que alcanzó realmente el río en la ciudad y si inundó las zonas bajas. El grupo revisa si la probabilidad estimada y la decisión recomendada habrían sido razonables, y qué parámetro (deriva, dispersión, cota crítica) conviene corregir. Estos datos no se usan para construir el modelo.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Plantea una necesidad real de decisión para la autoridad local y no entrega ninguna regla, criterio ni modelo listo para aplicar. | — |
| 2 | abierta | 2 | La pregunta admite varios enfoques defendibles: reglas de umbral, costo esperado o evacuación por zonas. No prescribe procedimiento y no hay instrucciones posteriores que encaucen la ruta. | — |
| 3 | decisiones | 2 | Resolver exige suponer cómo evoluciona el río, estimar costos y probabilidades, decidir cómo valorar las vidas frente a los costos y seleccionar qué información solicitar. | — |
| 4 | realismo | 2 | Es una situación real de gestión de emergencias, tomada de un hecho noticioso. | — |
| 5 | autenticidad | 2 | El tema y los datos de la noticia (la evacuación real de Alberdi, su población y el nivel del río) son el núcleo de la tarea. Los recursos R2 a R5 son supuestos de escenario construidos, pero no desplazan el componente auténtico central. | — |
| 6 | contexto | 2 | La geografía, los costos sociales y la confianza de la población condicionan el modelo, en particular la evacuación parcial. El contexto también es indispensable para interpretar y juzgar la recomendación. | — |
| 7 | ciclo | 2 | Recomendar a la autoridad obliga a comprender la situación, simplificar la incertidumbre, construir un modelo de decisión, trabajarlo e interpretarlo como recomendación, y luego validarlo. El enunciado no deja hecha ninguna de estas fases. | — |
| 8 | validacion | 2 | R5 aporta evidencia independiente y posterior, no usada en la construcción del modelo, con la cual contrastar la decisión recomendada. | — |
| 9 | nivel | 2 | El contexto es comprensible y significativo. La demanda (decisión bajo incertidumbre, probabilidad, costo esperado, optimización por zonas) corresponde a las herramientas del nivel U. | — |
| 10 | autodiferenciacion | 2 | Se puede entrar con un razonamiento cualitativo de umbrales y escalar hasta modelos probabilísticos de la crecida, costos esperados con penalización por pérdida de confianza o análisis de sensibilidad. | — |
| 11 | fecundidad | 2 | Abre preguntas sobre decisiones repetidas, el valor de esperar información y la comparación entre modelos de evacuación total y parcial y sus límites. | — |
| 12 | recursos | 1 | Los recursos no revelan el modelo, pero son solo cualitativos: no dan la serie de niveles, la cota a la que se inundan las zonas bajas ni la población por zona, y esos datos no son fáciles de obtener. Dudo entre 1 y 2 porque una respuesta paramétrica es posible sin cifras, y por eso asigno el menor. | — |
| | **Total** | **23/24** | | |

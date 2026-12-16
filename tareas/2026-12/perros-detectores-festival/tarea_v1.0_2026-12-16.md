# ¿Sirven los perros para encontrar drogas en un festival?

Tarea `2026-12-perros-detectores-festival` · versión 1 · 2026-12-15 · nivel S · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-perros-detectores-festival
titulo: ¿Sirven los perros para encontrar drogas en un festival?
estado: verificada
version: 1
fecha: '2026-12-15'
noticia:
  noticia_id: 2026-12-15-guardian-experts-say-sniffer-dogs-encourage-harmful
  medio: The Guardian
  titulo: Experts say sniffer dogs encourage harmful drug taking at festivals. NSW police is keeping them anyway
  fecha: '2026-12-15'
  url: https://www.theguardian.com/australia-news/2026/dec/15/sydney-epik-festival-deaths-nsw-police-drug-sniffer-dogs-pill-testing-ntwnfb
  resumen_propio: Two young men died at a Sydney dance festival, renewing pressure on New South Wales to rethink police tactics. Experts argue that drug-sniffing dogs push attendees toward riskier drug use, yet police keep deploying them, now outside the venue, while the state's pill-testing trial stays limited and critics want community-based checking.
  cifras_usadas:
  - valor: 127
    unidad: muestras de droga
    que_es: muestras analizadas por el servicio de testeo en el festival Epik
    localizador:
      fuente: noticia
      ubicacion: párrafo 13
  - valor: 30%
    unidad: precisión
    que_es: exactitud de los perros detectores de drogas según la policía, citada en un tribunal
    localizador:
      fuente: noticia
      ubicacion: párrafo 14
  - valor: 11
    unidad: personas
    que_es: personas acusadas por posesión de una droga prohibida en el festival Epik
    localizador:
      fuente: noticia
      ubicacion: párrafo 16
  - valor: 20,000
    unidad: personas
    que_es: asistentes al festival Epik, que duró un solo día
    localizador:
      fuente: noticia
      ubicacion: párrafo 35
nivel_principal: S
sub_tramo: S2
variantes:
  abajo: S
  arriba: U
area: salud
contenidos_matematicos:
- porcentajes y proporcionalidad
- probabilidad condicional
- estimación
- análisis de sensibilidad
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
En el festival de música electrónica Epik, en Sídney, murieron dos jóvenes, y la policía de Nueva Gales del Sur decidió seguir usando perros detectores de drogas. Según lo que se dijo en un tribunal, la precisión de los perros es de 30 %. Al festival, que duró un solo día, asistieron 20.000 personas y 11 personas fueron acusadas de posesión de una droga prohibida. En el mismo festival, un servicio de análisis de pastillas examinó 127 muestras de droga. Algunas personas piden terminar con los perros y otras quieren mantenerlos. Ustedes asesoran a una comisión de salud que debe dar una recomendación. ¿Son los perros una buena herramienta para encontrar drogas en un festival como este? ¿A cuánta gente revisan sin que lleve nada? ¿Qué recomendarían y por qué? Pueden pedir información adicional.
```

```text foto_descripcion
Ícono de un perro con correa frente a la entrada de un festival, con una lupa sobre una mochila.
```

### 1.1 Variante hacia abajo (tramo S1)

Se aclara que las personas acusadas fueron todas detectadas gracias a una señal del perro y se pide solo estimar cuántas revisiones terminaron sin hallazgo, comparando con el total de asistentes en porcentaje, sin análisis de sensibilidad.

### 1.2 Variante hacia arriba (tramo U)

Se pide un modelo probabilístico con sensibilidad y especificidad del perro, prevalencia estimada con otra fuente, análisis de sensibilidad a los supuestos y crítica de qué mide realmente el 30 %; se discuten costos de errores.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Resumen de los datos que el grupo recibe de entrada | Asistentes al festival: 20.000 personas. Precisión de los perros según la policía en un tribunal: 30 %. Personas acusadas de posesión: 11. Muestras analizadas por el servicio de análisis: 127. | de_entrada | P1-MRS | noticia, párrafos 13, 14, 16 y 35 |
| R2 | Cómo se usan los perros en la entrada | Supuesto del escenario: cuando un perro marca a una persona en la entrada, la policía le revisa la mochila y la ropa; si no encuentra nada, la persona entra al festival. | a_solicitud | P2-RM | supuesto del escenario |
| R3 | Información que no entregó la policía | Supuesto del escenario: la policía no informó cuántas personas fueron marcadas por los perros ni cuántas revisiones terminaron sin hallazgo; el grupo debe estimarlo con los datos que tiene. | a_solicitud | P2-RM | supuesto del escenario |
| R4 | Origen de las muestras del servicio de análisis | Supuesto del escenario: las personas que entregaron muestras al servicio de análisis eran asistentes del mismo festival que habían pasado por la misma entrada con perros. | a_solicitud | P6-VAL | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Interpretar qué significa 30 % de precisión y qué se quiere saber: eficacia para encontrar droga y personas revisadas sin motivo. | El grupo escribe con sus palabras qué cuenta como acierto del perro y qué pregunta responderá. | B12 |
| P2-RM Simplificar | Decidir qué datos usar (11, 20.000, 127, 30 %) y suponer qué parte de las acusaciones vino de los perros y si cada muestra es de una persona distinta. | Lista de supuestos explícitos y tarjetas pedidas (R2, R3). | B23 |
| P3-MM Matematizar | Traducir a una relación entre señales, hallazgos y porcentaje de asistentes, por ejemplo hallazgos igual a 30 % de las señales. | Ecuación o tabla de frecuencias con incógnitas definidas. | B34 |
| P4-WM Trabajar | Calcular señales estimadas, revisiones sin hallazgo y cobertura respecto de las muestras analizadas, con al menos dos valores del supuesto. | Cálculos con porcentajes y razones, y tabla de escenarios. | B45 |
| P5-INT Interpretar | Traducir los números a personas revisadas sin motivo y a qué parte de la droga presente se detecta. | Frases que interpretan cada resultado en el contexto del festival. | B56 |
| P6-VAL Validar | Contrastar la cobertura estimada con las 127 muestras y con lo que dice la tarjeta R4, y probar si el resultado cambia con otros supuestos. | Comparación escrita entre el modelo y la evidencia independiente, con sensibilidad. | B67 |
| P7-EXP Exponer | Redactar una recomendación a la comisión de salud con cifras y límites. | Informe o presentación con recomendación, supuestos y qué datos faltarían. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Se interpreta 30 % de precisión como la fracción de señales del perro que terminan con hallazgo.
- Una parte conocida p (entre la mitad y todas) de las 11 acusaciones se originó en señales de perros.
- Cada una de las muestras analizadas corresponde a una persona distinta y a droga que llevaba en el festival.
- Los asistentes pasan una sola vez por la entrada con perros.

### Solución de referencia

1) Interpretar 30 % como la fracción de señales que terminan en hallazgo. 2) Suponer que las 11 acusaciones vienen de señales de perro (o una fracción p de ellas). 3) Señales estimadas = 11 / 0,3, aproximadamente 37. 4) Revisiones sin hallazgo = 37 menos 11, aproximadamente 26. 5) Porcentaje de asistentes revisados = 37 / 20.000, aproximadamente 0,18 %. 6) Cobertura: si cada una de las 127 muestras es de una persona distinta con droga, los perros llevaron a acusación a 11 de al menos 127, alrededor de 9 %. 7) Recomendar sopesando el costo de revisar sin hallazgo, la baja cobertura y los efectos sobre las conductas de consumo señalados por los expertos.

**Resultado.** Aproximadamente 37 señales, unas 26 revisiones sin hallazgo (0,18 % de los asistentes) y una cobertura de cerca de 9 % como cota superior de lo que los perros encuentran. La recomendación depende del criterio (reducir daño, incautar droga, costo para los asistentes).

**Rango aceptable.** Si entre la mitad y la totalidad de las acusaciones vienen de perros: entre 18 y 37 señales, entre 13 y 26 revisiones sin hallazgo, y cobertura entre 4 % y 9 %. Cualquier recomendación argumentada con estos órdenes de magnitud y supuestos explícitos es aceptable.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Tabla de frecuencias | S1 | Hallazgos = 0,3 por señales; se despeja señales con las 11 acusaciones y se resta para obtener revisiones sin hallazgo. | Alrededor de 37 señales y 26 sin hallazgo. |
| R2 | Escenarios con fracción p | S2 | Señales = 11 p / 0,3 para p entre 0,5 y 1; se compara con el total de asistentes. | Entre 18 y 37 señales; entre 13 y 26 sin hallazgo; menos de 0,2 % de asistentes revisados. |
| R3 | Cobertura frente a las muestras | S2 | Razón entre acusaciones por señal de perro y muestras analizadas, 11 / 127, con análisis de qué pasa si hay más de una muestra por persona. | Cobertura de 9 % o menos: los perros dejan pasar a la mayoría de quienes llevan droga. |
| R4 | Modelo probabilístico con sensibilidad y especificidad | U | Probabilidad condicional (Bayes) con prevalencia estimada desde las muestras, sensibilidad y especificidad supuestas del perro y su valor predictivo. | Valor predictivo positivo cercano a 30 % compatible con baja prevalencia y falsos positivos; recomendación sujeta a costos de errores. |

### Modelo inadecuado (R5)

Interpretar 30 % de precisión como que el perro se equivoca con el 70 % de los 20.000 asistentes (14.000 revisiones erróneas). La precisión se aplica solo a las personas marcadas, no a todos los asistentes, y el resultado sobreestima enormemente las revisiones sin hallazgo.

### Evidencia de validación (independiente del modelo)

Después de modelar, el grupo contrasta la cobertura estimada con las 127 muestras analizadas por el servicio de análisis y con la tarjeta R4 (muestras de personas que pasaron por la misma entrada): si el modelo implica que los perros detectan casi toda la droga, es incompatible con que solo 11 personas fueran acusadas frente a 127 muestras.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Plantea una necesidad real: asesorar una recomendación. No entrega ninguna regla ni modelo, y queda por decidir cómo interpretar la precisión y cómo relacionarla con los acusados y las muestras. | — |
| 2 | abierta | 2 | La subpregunta señala una magnitud sin prescribir el método. La pregunta central admite varios modelos defendibles: falsos positivos a partir de 11 y 30 %, portadores no detectados a partir de las 127 muestras, o ambos. | — |
| 3 | decisiones | 2 | Resolver exige varias decisiones del grupo: suponer qué relación hay entre los acusados y los hallazgos, interpretar «precisión», estimar cuántas revisiones hubo y decidir cómo usar las 127 muestras. | — |
| 4 | realismo | 2 | Es una situación real de política pública, con un debate genuino sobre si mantener los perros detectores. | — |
| 5 | autenticidad | 2 | Las cifras proceden de un hecho y de una declaración real, según lo que declara la tarea, y son el núcleo del modelo. Hay supuestos del escenario construidos, pero son secundarios frente a los datos auténticos. | — |
| 6 | contexto | 2 | El contexto define qué cuenta como acierto o error y obliga a sopesar revisiones injustificadas frente a drogas no detectadas. Es indispensable para interpretar los resultados y formular la recomendación. | — |
| 7 | ciclo | 2 | Responder obliga a comprender qué significa la precisión, simplificar con supuestos, matematizar la cantidad de revisiones y de portadores no detectados, calcular, y volver a la situación para recomendar y juzgar. El enunciado no deja hecha ninguna fase. | — |
| 8 | validacion | 2 | Las 127 muestras son evidencia independiente de que circularon drogas que los perros no detectaron. Además, existen datos públicos sobre el uso de perros detectores en Nueva Gales del Sur con los que contrastar el modelo. | — |
| 9 | nivel | 2 | El contexto de festivales y la discusión sobre revisiones policiales son significativos para estudiantes de 16 a 18 años. La matemática requerida (proporciones, razonamiento condicional y estimación) está al alcance de S2. | — |
| 10 | autodiferenciacion | 2 | Hay un piso accesible: estimar los revisados sin hallazgo a partir de 11 y 30 %. El techo es alto: estimar la prevalencia y la sensibilidad, razonar de modo bayesiano y analizar la sensibilidad de la recomendación a los supuestos. | — |
| 11 | fecundidad | 2 | Los resultados abren preguntas sobre la sensibilidad frente a la precisión, el costo de las revisiones injustificadas y alternativas como el análisis de pastillas. También permiten comparar recomendaciones distintas. | — |
| 12 | recursos | 2 | Los datos clave están en el enunciado y los supuestos del escenario se entregan a solicitud. R3 obliga a estimar sin dar la estructura de la solución, y ningún material revela el modelo. | — |
| | **Total** | **24/24** | | |

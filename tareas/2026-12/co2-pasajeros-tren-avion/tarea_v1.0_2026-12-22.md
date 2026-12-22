# ¿Cuánto CO2 suman los pasajeros que cambiaron el tren por el avión?

Tarea `2026-12-co2-pasajeros-tren-avion` · versión 1 · 2026-12-21 · nivel S · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-co2-pasajeros-tren-avion
titulo: ¿Cuánto CO2 suman los pasajeros que cambiaron el tren por el avión?
estado: verificada
version: 1
fecha: '2026-12-21'
noticia:
  noticia_id: 2026-12-21-efeverde-greenpeace-la-crisis-del-tren-impulsa
  medio: EFE Verde
  titulo: 'Greenpeace: la crisis del tren impulsa los viajes en avión y agrava las emisiones'
  fecha: '2026-12-21'
  url: https://efeverde.com/greenpeace-la-crisis-del-tren-impulsa-los-viajes-en-avion-y-agrava-las-emisiones/
  resumen_propio: Greenpeace atribuye a los problemas del tren en 2026 un fuerte repunte de vuelos entre Madrid y ciudades como Barcelona, Valencia, Sevilla y Málaga, con el consiguiente aumento de emisiones. Su informe usa datos de Aena de enero a noviembre y de la CNMC del primer semestre, que muestran caídas de viajeros en tren, sobre todo hacia el sur peninsular. La organización pide a las administraciones garantizar un servicio ferroviario seguro y de calidad.
  cifras_usadas:
  - valor: 18,5 por ciento
    unidad: aumento de pasajeros en conexiones aéreas Madrid con Barcelona, Valencia, Sevilla y Málaga
    que_es: Incremento de pasajeros aéreos atribuido por Greenpeace a la crisis ferroviaria de 2026
    localizador:
      fuente: noticia
      ubicacion: párrafo 2
  - valor: '531.397'
    unidad: pasajeros
    que_es: Pasajeros aéreos adicionales frente a 2025 en las conexiones analizadas
    localizador:
      fuente: noticia
      ubicacion: párrafo 2
  - valor: '42.718'
    unidad: toneladas de CO2 equivalente
    que_es: Emisiones adicionales estimadas por Greenpeace en las conexiones aéreas analizadas
    localizador:
      fuente: noticia
      ubicacion: párrafo 2
  - valor: '183.750'
    unidad: pasajeros adicionales
    que_es: Pasajeros aéreos extra en la ruta Sevilla-Madrid
    localizador:
      fuente: noticia
      ubicacion: párrafo 5
  - valor: '205.896'
    unidad: pasajeros adicionales
    que_es: Pasajeros aéreos extra en la ruta Málaga-Madrid
    localizador:
      fuente: noticia
      ubicacion: párrafo 5
nivel_principal: S
sub_tramo: S1
variantes:
  abajo: P
  arriba: S
area: transporte_ciudad
contenidos_matematicos:
- estimación y órdenes de magnitud
- razones y tasas
- modelo lineal multiplicativo
- análisis de sensibilidad informal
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
Este año el servicio de trenes entre Madrid y varias ciudades de España ha tenido muchos problemas. Un informe de Greenpeace dice que, en las conexiones aéreas de Madrid con Barcelona, Valencia, Sevilla y Málaga, los pasajeros aumentaron un 18,5 por ciento: son 531.397 pasajeros más que el año anterior. Cada vuelo gasta combustible y emite CO2, y una autoridad de transporte quiere saber cuánto pesa este cambio para el clima. Su grupo asesora a esa autoridad. Sin buscar todavía la estimación de la organización, ¿cuántas toneladas de CO2 adicionales creen que produjo este aumento de pasajeros en avión? ¿Qué tan segura es su estimación y de qué depende? Pueden pedir información adicional.
```

```text foto_descripcion
Ícono de un avión y un tren enfrentados sobre un mapa simple de España, con líneas que parten desde Madrid hacia cuatro ciudades.
```

### 1.1 Variante hacia abajo (tramo P)

Se trabaja una sola ruta (Sevilla-Madrid, con sus pasajeros adicionales entregados como tarjeta). El docente acuerda con el grupo un único supuesto de emisión por pasajero. La validación es comparar órdenes de magnitud con la estimación de la organización, sin análisis de rangos.

### 1.2 Variante hacia arriba (tramo S2)

Se pide además separar el efecto bruto del neto, descontando lo que habría emitido el tren, con un rango de valores plausibles para cada parámetro y una discusión de cuál supuesto pesa más en el resultado.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de partida del enunciado | Aumento de 18,5 por ciento en pasajeros aéreos entre Madrid y Barcelona, Valencia, Sevilla y Málaga; 531.397 pasajeros más que el año anterior. | de_entrada | P1-MRS | noticia, párrafo 2 |
| R2 | Tarjeta: reparto de los pasajeros adicionales en dos de las rutas | Sevilla-Madrid: 183.750 pasajeros adicionales. Málaga-Madrid: 205.896 pasajeros adicionales. | a_solicitud | P2-RM | noticia, párrafo 5 |
| R3 | Tarjeta: sobre qué se cuentan los pasajeros y el tren | Supuesto del escenario: cada pasajero se cuenta una vez por viaje de un solo sentido, y una parte de los pasajeros adicionales habría viajado en tren si este hubiera funcionado con normalidad. | a_solicitud | P2-RM | supuesto del escenario |
| R4 | Tarjeta: estimación publicada por Greenpeace (para contrastar después de modelar) | Greenpeace estima 42.718 toneladas de CO2 equivalente adicionales en las conexiones aéreas analizadas. | a_solicitud | P6-VAL | noticia, párrafo 2 |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Aclarar qué significa pasajero adicional y emisión adicional, y distinguir pasajeros de vuelos. | El grupo reformula la pregunta con sus palabras y señala qué dato falta (distancia, emisión por persona). | B12 |
| P2-RM Simplificar | Decidir qué incluir (solo el vuelo o también el tren que se deja de usar), si se usa una ruta tipo o varias, y estimar distancia y emisión por pasajero-kilómetro. | Lista escrita de supuestos con valores estimados y justificados; tarjetas pedidas. | B23 |
| P3-MM Matematizar | Expresar la emisión total como producto de pasajeros, distancia y emisión por pasajero-kilómetro. | Expresión o esquema de cálculo con variables nombradas. | B34 |
| P4-WM Trabajar | Calcular el valor central y probar valores extremos de cada parámetro. | Cálculos con unidades coherentes (kilogramos a toneladas) y un rango. | B45 |
| P5-INT Interpretar | Traducir el resultado a una afirmación para la autoridad y decidir si es mucho o poco. | Frase con el resultado, su rango y la parte del aumento que se atribuye al tren. | B56 |
| P6-VAL Validar | Pedir la estimación publicada, compararla con la propia y revisar el supuesto que más la separa. | Comparación explícita entre ambas cifras y ajuste razonado de algún parámetro. | B67 |
| P7-EXP Exponer | Redactar un informe breve para la autoridad con el resultado, el rango y las limitaciones. | Informe o presentación con método, supuestos y conclusión. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Distancia media de un trayecto entre Madrid y estas ciudades (del orden de cientos de kilómetros), estimada por el grupo.
- Emisión de CO2 equivalente por pasajero y por kilómetro en un vuelo corto, estimada o buscada por el grupo.
- Cada pasajero adicional corresponde a un viaje de un solo sentido.
- Se decide si se cuenta solo la emisión bruta del vuelo o la neta, restando el tren.

### Solución de referencia

1) Tomar los 531.397 pasajeros adicionales como viajes de un solo sentido. 2) Estimar una distancia media d de unos 400 km (rango 350 a 450 km). 3) Estimar una emisión f de unos 0,2 kg de CO2 equivalente por pasajero-km (rango 0,15 a 0,25). 4) Emisión E = pasajeros × d × f = 531.397 × 400 × 0,2 kg = 42.511.760 kg, es decir, unas 42.500 toneladas. 5) Variar d y f para obtener un rango. 6) Validar pidiendo la estimación de la organización (42.718 toneladas) y calcular que equivale a unos 80,4 kg por pasajero adicional.

**Resultado.** Del orden de 40.000 toneladas de CO2 equivalente adicionales (valor central cerca de 42.500 toneladas, bruto, solo del vuelo).

**Rango aceptable.** Entre unas 28.000 y 60.000 toneladas con distancias de 350 a 450 km y emisiones de 0,15 a 0,25 kg por pasajero-km. En términos netos, descontando el tren, puede bajar a unas 35.000 toneladas.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Ruta tipo con distancia media | S1 | E = pasajeros × distancia media × emisión por pasajero-km, con una distancia y un factor estimados. | Unas 42.500 toneladas con 400 km y 0,2 kg por pasajero-km. |
| R2 | Ponderación por ruta | S2 | Suma por ruta: pasajeros de Sevilla (183.750) y Málaga (205.896) con su propia distancia estimada, y el resto (141.751) con una distancia media; luego se multiplica por el factor. | Unas 43.000 toneladas con distancias de 390, 420 y 400 km y 0,2 kg por pasajero-km. |
| R3 | Emisión por viaje directa | P | Se supone que un pasajero en un vuelo corto emite unos 80 kg de CO2 y se multiplica por los pasajeros adicionales. | Unas 42.500 toneladas. |
| R4 | Efecto neto descontando el tren | U | E neta = E bruta × (1 − razón entre la emisión por pasajero del tren y la del avión), con una fracción de pasajeros que venía del tren como parámetro. | Unas 35.400 toneladas si todos venían del tren y este emite una sexta parte; mayor si solo una parte venía del tren. |

### Modelo inadecuado (RX)

Multiplicar los pasajeros adicionales por las emisiones de un avión completo atribuye a cada persona lo que emite todo el vuelo. Un avión lleva a cientos de pasajeros, así que el resultado se dispara por un factor del orden de cientos y queda lejos de cualquier valor verificable.

### Evidencia de validación (independiente del modelo)

La estimación publicada por Greenpeace (42.718 toneladas de CO2 equivalente), que el grupo recibe solo después de tener su propia estimación y no usa para construir el modelo. Se compara el valor total y el valor por pasajero (unos 80,4 kg) y se discute qué supuesto explica la diferencia.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | La tarea plantea una necesidad real de asesoría y no entrega factor de emisión, fórmula ni procedimiento. El grupo debe construir el modelo que vincule pasajeros con toneladas de CO2. | — |
| 2 | abierta | 2 | La pregunta no prescribe el método. Admite modelos defendibles distintos, por ejemplo emisión por pasajero-km según distancias por ruta o emisión por vuelo según ocupación, y no hay instrucciones posteriores que encaucen una ruta. | — |
| 3 | decisiones | 2 | Para resolver hay que estimar distancias, emisiones por pasajero o por vuelo y ocupación, y decidir cómo repartir los pasajeros entre rutas. También hay que solicitar u obtener información pertinente, lo que corresponde al descriptor de 2. | — |
| 4 | realismo | 2 | La situación es real y actual: los problemas ferroviarios y el aumento de pasajeros aéreos tienen un impacto climático. El encuadre de asesoría es plausible y no forzado. | — |
| 5 | autenticidad | 2 | Los datos provienen de un informe de Greenpeace citado en la noticia y son el núcleo de la tarea. La estimación publicada (R4) también es un componente auténtico, por lo que lo auténtico está integrado de forma sustantiva. | — |
| 6 | contexto | 2 | Las rutas concretas condicionan las distancias y el reparto de pasajeros. El contexto es necesario además para interpretar la incertidumbre y contrastar con la estimación de Greenpeace. | — |
| 7 | ciclo | 2 | La tarea obliga a comprender la situación, simplificar con supuestos, matematizar con tasas, calcular, interpretar el resultado y juzgar su confiabilidad. El enunciado no deja ninguna fase hecha. | — |
| 8 | validacion | 2 | R4 es evidencia independiente, no usada en la construcción del modelo, que permite contrastar la estimación después de modelar. | — |
| 9 | nivel | 2 | El contexto y el lenguaje son comprensibles para estudiantes de 13 a 15 años. La matemática requerida (razones, tasas, porcentajes y un modelo lineal) corresponde a las herramientas esperables de S1. | — |
| 10 | autodiferenciacion | 2 | El piso es razonable: basta multiplicar los pasajeros por una emisión estimada por pasajero. La propia tarea admite soluciones más sofisticadas, con distancias por ruta, ocupación de vuelos, rangos de incertidumbre y fracción de pasajeros desviados del tren. | — |
| 11 | fecundidad | 2 | La tarea abre preguntas sobre qué parte del aumento se atribuye al tren, la sensibilidad a supuestos y la comparación con la cifra de Greenpeace. También permite comparar modelos y examinar sus límites. | — |
| 12 | recursos | 2 | Los datos faltantes (distancias y emisión por pasajero-km) pueden solicitarse o encontrarse con una búsqueda simple al alcance de S1. Las tarjetas aportan datos y supuestos sin revelar el modelo, y la cifra de contraste se reserva para después. | — |
| | **Total** | **24/24** | | |

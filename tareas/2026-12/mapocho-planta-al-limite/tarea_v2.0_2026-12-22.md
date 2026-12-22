# ¿Llegó la planta de Los Bronces a su límite?

Tarea `2026-12-mapocho-planta-al-limite-v2` · versión 2 · 2026-12-22 · nivel S · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-mapocho-planta-al-limite-v2
titulo: ¿Llegó la planta de Los Bronces a su límite?
estado: verificada
version: 2
fecha: '2026-12-22'
noticia:
  noticia_id: 2026-12-22-ciper-descargas-al-rio-mapocho
  medio: CIPER Chile
  titulo: 'Descargas al río Mapocho: Anglo American no reportó a la SMA falla en su planta de tratamiento de aguas que agudizó la crisis'
  fecha: '2026-12-22'
  url: https://www.ciperchile.cl/2026/12/22/descargas-al-rio-mapocho-anglo-american-no-reporto-a-la-sma-falla-en-su-planta-de-tratamiento-de-aguas-que-agudizo-la-crisis/
  resumen_propio: Según CIPER, la planta que neutraliza las aguas ácidas de Los Bronces trabajaba con una sola línea de cal desde dos semanas antes de la primera descarga al Mapocho, y la minera no informó esa falla a la SMA. Anglo American sostiene que la planta igual procesó más agua de lo habitual; la SMA afirma que los caudales no superaron la capacidad de recirculación, y un geólogo consultado habla de una sobrecarga del sistema.
  cifras_usadas:
  - valor: 2.200 m³/h
    unidad: metros cúbicos por hora de refino
    que_es: Caudal de refino que, según Anglo American, procesó la planta durante la contingencia
    localizador:
      fuente: noticia
      ubicacion: párrafo 20
  - valor: 1.300 m³/h
    unidad: metros cúbicos por hora de refino
    que_es: Caudal de refino en condición normal, según Anglo American
    localizador:
      fuente: noticia
      ubicacion: párrafo 20
  - valor: 880 L/s
    unidad: litros por segundo
    que_es: Capacidad de recirculación hacia el embalse Los Bronces que cita la SMA
    localizador:
      fuente: noticia
      ubicacion: párrafo 22
  - valor: 22%
    unidad: por ciento de agua circulante
    que_es: Sobrecarga mínima del sistema que señala el geólogo consultado, según el expediente de la SMA
    localizador:
      fuente: noticia
      ubicacion: párrafo 28
nivel_principal: S
sub_tramo: S1
variantes:
  abajo: P
  arriba: S
area: medio_ambiente
contenidos_matematicos:
- razones y tasas
- conversión de unidades
- porcentaje de variación
- comparación de escenarios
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
El río Mapocho recibió descargas desde la minera Los Bronces, de Anglo American. La planta de la mina neutraliza aguas ácidas con cal y, según un reportaje de CIPER, trabajaba con una sola línea de cal cuando empezó el problema. La empresa dice que la planta procesó 2.200 m³/h de refino (la solución ácida que circula por la planta), mientras que en condición normal procesa 1.300 m³/h. La Superintendencia del Medio Ambiente (SMA) afirma que los caudales no superaron la capacidad de recirculación hacia el embalse, que cita como 880 L/s. Otras personas consultadas hablan de una sobrecarga del sistema. Ustedes asesoran a un equipo de periodistas que quiere explicar con números si la planta estuvo dentro de sus límites o los superó. ¿Qué conclusión pueden defender y qué tan segura es? Pueden pedir información adicional.
```

```text foto_descripcion
Ícono sencillo: corte lateral del río Mapocho con una tubería que sale de una planta y un medidor de caudal con dos agujas rotuladas normal y contingencia.
```

### 1.1 Variante hacia abajo (tramo P)

El enunciado entrega además la capacidad de recirculación ya expresada por hora (3.168 m³/h, cifra de la noticia, párrafo 22) y la pregunta se centra en cuánto más que lo normal trabajó la planta y si el caudal de la contingencia supera esa capacidad. Se valida solo comparando con las cifras de la noticia, sin tratar la sobrecarga del geólogo.

### 1.2 Variante hacia arriba (tramo S2)

Se pide además explorar qué caudal adicional o qué capacidad efectiva reducida haría compatible la afirmación de sobrecarga, con sensibilidad sobre un rango de supuestos y comparando al menos dos interpretaciones del porcentaje de sobrecarga.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de partida: caudales de refino y capacidad de recirculación citada por la SMA | Caudal de refino durante la contingencia, según Anglo American: 2.200 m³/h. Caudal de refino en condición normal, según Anglo American: 1.300 m³/h. Capacidad de recirculación hacia el embalse Los Bronces que cita la SMA: 880 L/s. | de_entrada | P1-MRS | noticia, párrafo 20; noticia, párrafo 22 |
| R2 | Observación sobre el agua que el sistema debía procesar durante la contingencia | Según especialistas y la SMA, los deshielos aumentaron las aguas contaminadas que el sistema debía procesar. | a_solicitud | P2-RM | noticia, párrafo 9 |
| R4 | Estimación del geólogo consultado, dato independiente para contrastar | Según el expediente de la SMA, un geólogo consultado señala una sobrecarga mínima del sistema de 22% del agua circulante. | a_solicitud | P6-VAL | noticia, párrafo 28 |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Distinguir qué magnitud mide cada actor (refino procesado, capacidad de recirculación, sobrecarga) y en qué unidades. | Lista rotulada de magnitudes con sus unidades y la pregunta reformulada con palabras propias. | B12 |
| P2-RM Simplificar | Decidir qué agua cuenta (solo refino o refino más otras aguas que circularon, por ejemplo por deshielo) y si la capacidad se toma completa o reducida por trabajar con una sola línea de cal. | Lista escrita de supuestos y solicitud de información sobre qué otras aguas circulaban. | B23 |
| P3-MM Matematizar | Elegir una unidad común y expresar la comparación como razón o diferencia; plantear un caudal adicional desconocido o un factor de capacidad efectiva como parámetro. | Expresiones como 2.200 dividido por la capacidad en m³/h, o 2.200 más x comparado con la capacidad. | B34 |
| P4-WM Trabajar | Convertir litros por segundo a metros cúbicos por hora y calcular razones, porcentajes y el umbral de caudal adicional. | Cálculos con la conversión de 880 por 3.600 y resultados como 69% de uso y 968 m³/h de margen. | B45 |
| P5-INT Interpretar | Traducir los resultados a una respuesta periodística: dentro o fuera de capacidad, con qué margen y bajo qué supuesto sobre el agua adicional. | Frase de conclusión condicionada a los supuestos elegidos. | B56 |
| P6-VAL Validar | Contrastar el modelo con la sobrecarga mínima señalada por el geólogo y revisar los supuestos si el modelo inicial no la reproduce. | Comparación escrita entre el resultado del modelo y el 22%, con el caudal adicional o la capacidad efectiva ajustados. | B67 |
| P7-EXP Exponer | Preparar una explicación breve para periodistas con un gráfico que muestre los caudales en la misma unidad. | Gráfico de barras con caudal normal, caudal de la contingencia y capacidad en m³/h, más una conclusión de dos oraciones. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- El caudal de refino es una parte del agua circulante; el caudal adicional al refino (otras aguas, por ejemplo por deshielo) es desconocido y lo decide el grupo, tratándolo como parámetro x o acotándolo con la estimación de sobrecarga del geólogo.
- El caudal alto se mantuvo constante durante la contingencia.
- Los caudales de Anglo American y la capacidad citada por la SMA se miden en puntos comparables del sistema.
- Trabajar con una sola línea de cal pudo reducir la capacidad efectiva en una fracción desconocida, que el grupo puede explorar como parámetro.

### Solución de referencia

1) Convertir la capacidad: 880 L/s por 3.600 s/h = 3.168.000 L/h = 3.168 m³/h. 2) Comparar contingencia con normal: 2.200 dividido por 1.300 ≈ 1,69, es decir ≈ 69% más (diferencia de 900 m³/h). 3) Comparar con la capacidad usando solo el refino: 2.200 dividido por 3.168 ≈ 0,69, o sea ≈ 69% de uso y un margen de 968 m³/h (≈ 31%); en condición normal el uso era ≈ 41%. 4) Con solo el refino, la afirmación de la SMA sería coherente. 5) Explorar supuestos: con la información de que los deshielos aumentaron el agua contaminada, plantear un caudal adicional x de otras aguas; se supera la capacidad cuando 2.200 + x > 3.168, es decir x > 968 m³/h. Alternativamente, si la capacidad efectiva es una fracción f de 3.168, hay sobrecarga cuando f < 0,69. 6) Validar con el 22%, que la nota expresa como porcentaje del agua circulante y admite más de una lectura. Si se lee como exceso sobre la capacidad: caudal total ≈ 1,22 por 3.168 ≈ 3.865 m³/h, o sea ≈ 1.665 m³/h además del refino, o una capacidad efectiva ≈ 2.200 dividido por 1,22 ≈ 1.803 m³/h (≈ 57% de 3.168). Si se lee como la fracción del agua circulante que excede la capacidad: caudal total ≈ 3.168 dividido por 0,78 ≈ 4.062 m³/h, o sea ≈ 1.862 m³/h además del refino, o una capacidad efectiva ≈ 0,78 por 2.200 ≈ 1.716 m³/h. 7) Concluir con la salvedad de qué agua y qué capacidad se cuentan.

**Resultado.** Con solo el refino, el caudal de la contingencia es ≈ 69% mayor que el normal y equivale a ≈ 69% de la capacidad de 3.168 m³/h: dentro de la capacidad. Según cómo se lea el porcentaje, la sobrecarga mínima de 22% requiere entre ≈ 1.665 y ≈ 1.862 m³/h adicionales al refino, o una capacidad efectiva de a lo más ≈ 1.716 a 1.803 m³/h. La conclusión defendible: lo que diga la SMA o el geólogo depende de qué agua y qué capacidad se estén contando.

**Rango aceptable.** Aumento respecto de lo normal: 65% a 70%. Uso de la capacidad con solo refino: 68% a 70%. Caudal adicional necesario para superar la capacidad: ≈ 950 a 1.000 m³/h. Caudal adicional compatible con el 22%: ≈ 1.600 a 1.900 m³/h, según la lectura del porcentaje. Se acepta cualquier conclusión que declare qué agua y capacidad compara y con qué supuestos, y que revise su modelo tras contrastar con el 22%.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Conversión de unidades y razones | S1 | Convertir 880 L/s a m³/h y calcular las razones 2.200/1.300 y 2.200/3.168 como porcentajes. | 69% más que lo normal; 69% de la capacidad con solo refino; margen de ≈ 968 m³/h. |
| R2 | Comparación aditiva en una misma unidad | P | Expresar todo en m³/h y trabajar con diferencias: 2.200 − 1.300 y 3.168 − 2.200. | 900 m³/h más que lo normal; faltaban 968 m³/h para llegar a la capacidad. |
| R3 | Caudal adicional desconocido con umbral | S2 | Plantear 2.200 + x frente a 3.168 y despejar el umbral x*, graficando el porcentaje de uso en función de x. | x* ≈ 968 m³/h; con el 22% se infiere x ≈ 1.665 m³/h. |
| R4 | Capacidad efectiva reducida | S2 | Tomar la capacidad efectiva como f por 3.168 y estudiar la razón 2.200/(f por 3.168) para distintos valores de f. | Hay sobrecarga si f < 0,69; el 22% corresponde a f ≈ 0,57. |

### Modelo inadecuado (RX)

Dividir 2.200 por 880 sin convertir unidades y concluir que el caudal fue 2,5 veces la capacidad. Mezcla m³/h con L/s: 880 L/s equivalen a 3.168 m³/h y la razón real con solo refino es ≈ 0,69.

### Evidencia de validación (independiente del modelo)

Después de construir su modelo con el refino, la capacidad de recirculación convertida por el grupo y un supuesto sobre el agua adicional (resultado inicial con solo refino: ≈ 69% de uso, sin sobrecarga), el grupo pide la estimación del geólogo (sobrecarga mínima de 22%). Contrasta: su primer modelo no reproduce la sobrecarga, lo que obliga a revisar supuestos (caudal adicional de otras aguas o capacidad efectiva reducida) y a ver qué valores los vuelven compatibles.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Plantea una necesidad real: arbitrar entre afirmaciones en conflicto. No entrega una regla ni un modelo; quien resuelve debe decidir qué límite comparar y con qué cifras. | — |
| 2 | abierta | 2 | La pregunta no prescribe el procedimiento y admite varias conclusiones defendibles según el límite que se considere: recirculación, capacidad de neutralización con una línea o agua circulante total. | — |
| 3 | decisiones | 2 | Hay que seleccionar qué cifras son comparables (refino frente a recirculación), suponer qué significa «límite» y cómo afecta operar con una sola línea, y decidir si pedir más información. Son decisiones de modelación sustantivas. | — |
| 4 | realismo | 2 | Es un hecho real y actual con actores identificables, y la pregunta tiene sentido fuera de la escuela. | — |
| 5 | autenticidad | 2 | El tema, las cifras de la empresa y de la SMA y el reportaje de CIPER son el núcleo de la tarea. Son componentes auténticos integrados de manera sustantiva. | — |
| 6 | contexto | 2 | El contexto define qué capacidades son comparables y qué se entiende por sobrecarga. También es necesario para interpretar la conclusión y juzgar su seguridad ante versiones en conflicto. | — |
| 7 | ciclo | 2 | Responder obliga a recorrer el ciclo: comprender las versiones, estructurar qué límite comparar, matematizar con tasas y conversión de unidades, calcular, interpretar para los periodistas y juzgar la seguridad de la conclusión. Ninguna fase queda hecha por el enunciado. | — |
| 8 | validacion | 2 | R4 es un dato independiente, no usado en la construcción del modelo, con el cual contrastar la conclusión. | — |
| 9 | nivel | 2 | El enunciado explica los términos técnicos y el tema es pertinente para estudiantes chilenos. La matemática requerida (tasas, conversión L/s a m³/h, porcentajes) está en las herramientas de S1. | — |
| 10 | autodiferenciacion | 2 | Hay piso accesible: comparar caudales o calcular el aumento porcentual. El techo es alto: integrar la operación con una línea, los deshielos y el 22% de sobrecarga, construir escenarios y analizar la incertidumbre. | — |
| 11 | fecundidad | 2 | Las conclusiones dependen del límite elegido, lo que permite comparar soluciones y discutir los límites de cada versión. Abre preguntas sobre capacidad de diseño y deshielos. | — |
| 12 | recursos | 1 | Los materiales no revelan el modelo. Pero la capacidad de neutralización de una línea de cal, imprescindible para juzgar ese límite, no se entrega ni es obtenible para S1. Tampoco se da el agua circulante total que da sentido al 22%. Dudé entre 1 y 2 porque la pregunta pide estimar la seguridad de la conclusión; elegí el menor. | — |
| | **Total** | **23/24** | | |

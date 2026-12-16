# ¿Cuánto terreno nuevo tendrá la reserva y cómo explicárselo a otros cursos?

Tarea `2026-12-cuanto-terreno-nuevo-reserva-v2` · versión 2 · 2026-12-16 · nivel P · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-cuanto-terreno-nuevo-reserva-v2
titulo: ¿Cuánto terreno nuevo tendrá la reserva y cómo explicárselo a otros cursos?
estado: verificada
version: 2
fecha: '2026-12-16'
noticia:
  noticia_id: 2026-12-15-bbc-first-area-opens-in-nature-reserve
  medio: BBC News
  titulo: First area opens in nature reserve expansion project
  fecha: '2026-12-15'
  url: https://www.bbc.co.uk/news/articles/c8vg2yey0dvko?at_medium=RSS&at_campaign=rss
  resumen_propio: A wildlife site near St Neots in Cambridgeshire has opened its first newly added section to visitors as part of a multi-year plan to enlarge it. Once gravel digging ends and restoration finishes, the land will gain extra lakes and islands and better walking and cycling links, with full public access only expected around the end of the decade.
  cifras_usadas:
  - valor: 78 hectares
    unidad: hectáreas
    que_es: Superficie actual de la reserva Paxton Pits antes de la ampliación
    localizador:
      fuente: noticia
      ubicacion: párrafo 3
  - valor: 280
    unidad: hectáreas
    que_es: Superficie prevista de la reserva tras la ampliación
    localizador:
      fuente: noticia
      ubicacion: párrafo 3
nivel_principal: P
variantes:
  abajo: null
  arriba: S
area: medio_ambiente
contenidos_matematicos:
- Resta y comparación multiplicativa
- Unidades de superficie
- Estimación y medición
- Razones y porcentajes simples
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
En Cambridgeshire, Inglaterra, hay una reserva natural llamada Paxton Pits, donde viven aves y otros animales y la gente sale a pasear. Hoy tiene 78 hectáreas, pero se está ampliando: cuando termine el proyecto tendrá 280 hectáreas, con más lagos, islas y senderos. Una profesora quiere que su curso entienda de verdad cuánto terreno nuevo se agregará, porque la palabra hectárea les suena lejana. Les pide a los grupos preparar una explicación para mostrar a otros cursos, usando cosas que conozcan de su colegio o de su barrio. ¿Cuánto terreno nuevo se agregará y cómo podrían hacérselo sentir a otros estudiantes con comparaciones que se entiendan? Pueden pedir información adicional.
```

```text foto_descripcion
Dibujo sencillo de un mapa: un contorno pequeño (la reserva actual) dentro de un contorno más grande (la reserva futura), con íconos de un ave, un lago y una isla.
```

### 1.1 Variante hacia abajo

No hay.

### 1.2 Variante hacia arriba (tramo S1)

Se pide además expresar el crecimiento como razón y porcentaje, elegir un segundo lugar de comparación con distinta forma y justificar cuál comparación es más honesta; el grupo debe pedir por su cuenta la tarjeta con la equivalencia entre hectárea y metros cuadrados y decidir cómo usarla.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de superficie de la reserva | Superficie actual de la reserva: 78 hectáreas. Superficie prevista tras la ampliación: 280 hectáreas. | de_entrada | P1-MRS | noticia, párrafo 3 |
| R2 | Tarjeta sobre qué mide una hectárea | Una hectárea es una unidad para medir la superficie de terrenos grandes, como parques, campos o reservas. Indica cuánto suelo cubre un lugar, no cuánto mide de largo. Una hectárea equivale a diez mil metros cuadrados: es la superficie de un cuadrado de cien metros por lado. | a_solicitud | P1-MRS | otra fuente: Oficina Internacional de Pesas y Medidas (BIPM), folleto del Sistema Internacional de Unidades |
| R3 | Material disponible en el colegio | Supuesto del escenario: el curso dispone de huincha, cuerdas y un patio de forma rectangular que se puede medir, y puede pedir una cancha cercana como lugar de referencia. | a_solicitud | P3-MM | supuesto del escenario |
| R4 | Lugar conocido para contrastar | Supuesto del escenario: la municipalidad publica la superficie de algunos parques de la comuna; el grupo puede consultarla una vez terminada su comparación para ver si cuadra. | a_solicitud | P6-VAL | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Distinguir qué significa cada cifra: 280 es la superficie total tras la ampliación, no el aumento; entender qué mide una hectárea. | El grupo reformula con sus palabras qué representa cada cifra y pide aclarar la unidad (solicita la tarjeta sobre la hectárea). | — |
| P2-RM Simplificar | Elegir con qué lugar conocido comparar y qué simplificar (patio rectangular, terreno plano, sin lagos). | Anotan el lugar elegido y la forma simplificada que le asignan. | B12 |
| P3-MM Matematizar | Decidir si se compara por diferencia, por cuántas veces cabe o por equivalencias con el patio. | Escriben una resta, una división o una conversión de unidades con sentido. | B23 |
| P4-WM Trabajar | Restar, dividir y convertir unidades de superficie; estimar y medir el patio. | Cálculos escritos y medidas del patio registradas. | B34 |
| P5-INT Interpretar | Traducir los números a una frase comprensible para otros estudiantes. | Frase del tipo: la parte nueva equivale a tantos patios. | B45 |
| P6-VAL Validar | Contrastar la comparación con la medición real del patio y con un parque conocido; revisar si el resultado es razonable. | Comparan su estimación con la medición hecha con huincha y con la superficie de un parque. | B56 |
| P7-EXP Exponer | Elegir un formato para mostrarlo a otros cursos (cartel, esquema a escala, cuadrícula en el patio). | Cartel o esquema con la comparación y los supuestos declarados. | B67 |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Las 280 hectáreas son la superficie total tras la ampliación y la reserva actual queda incluida.
- Se toma la superficie como terreno plano, sin descontar lagos ni islas.
- El patio o la cancha elegidos se tratan como rectángulos.
- La equivalencia entre hectárea y metros cuadrados se obtiene pidiendo la tarjeta R2 (qué mide una hectárea); el grupo debe decidir cómo usarla.

### Solución de referencia

1) Terreno nuevo = 280 - 78 = 202 hectáreas. 2) Con la equivalencia de la tarjeta R2, una hectárea son 10.000 m², así que 202 hectáreas son 2.020.000 m². 3) Medir el patio (por ejemplo 600 m²) y dividir: 2.020.000 / 600 ≈ 3.367 patios. 4) Alternativa: razón 280 / 78 ≈ 3,6, la reserva futura es unas tres veces y media la actual. 5) Escoger la comparación que mejor se entienda y decir qué supuestos se usaron.

**Resultado.** Se agregan 202 hectáreas; la reserva final será cerca de 3,6 veces la actual; con un patio de 600 m², la parte nueva equivale a unos 3.400 patios.

**Rango aceptable.** El terreno nuevo es de unas 202 hectáreas (aproximado, porque la nota da la superficie final como unas 280 hectáreas). Las comparaciones dependen del lugar elegido: con patios de 300 a 1.000 m², entre unos 2.000 y 6.700 patios. Razón total entre 3,5 y 3,6.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Diferencia y equivalencia con el patio | P | Resta de superficies, conversión de hectáreas a metros cuadrados con la equivalencia de la tarjeta R2 y división por la superficie medida del patio. | 202 hectáreas; unos 3.400 patios de 600 m². |
| R2 | Cuántas veces cabe | P | Comparación multiplicativa: 280 dividido en 78 y 202 dividido en 78. | La reserva futura es unas 3,6 veces la actual; la parte nueva es unas 2,6 veces la actual. |
| R3 | Esquema a escala o cuadrícula | P | Dibujo proporcional con rectángulos o una cuadrícula donde cada cuadro representa una cantidad fija de hectáreas. | Dibujo en que la parte nueva ocupa cerca del 72 % del total, coherente con 202 de 280. |
| R4 | Porcentajes | S1 | Razón y porcentaje: aumento relativo 202 / 78 y parte actual 78 / 280. | Aumento de unos 259 %; la parte actual es cerca del 28 % del total. |

### Modelo inadecuado (R5)

Sumar 78 + 280 = 358 hectáreas como si 280 fuese solo la parte nueva: 280 ya es la superficie total tras la ampliación, así que el terreno nuevo es la diferencia y no la suma.

### Evidencia de validación (independiente del modelo)

Después de estimar, medir el patio con huincha y contrastar con la estimación por pasos; y comparar la equivalencia obtenida con la superficie publicada de un parque conocido de la comuna, verificando que la comparación sea coherente.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | Plantea una necesidad real: hacer comprensible una superficie grande. No entrega ninguna regla ni modelo de comparación; los estudiantes deben construirlo. | — |
| 2 | abierta | 2 | Admite muchas comparaciones defendibles (patio, canchas, manzanas del barrio, un cuadrado equivalente) y no prescribe un procedimiento. | — |
| 3 | decisiones | 2 | Hay que decidir qué referente usar, medirlo o estimarlo, solicitar la equivalencia de la hectárea y simplificar formas. Son decisiones de modelación genuinas. | — |
| 4 | realismo | 2 | La reserva y su ampliación son una situación real. Comunicar magnitudes con comparaciones cotidianas también es una práctica plausible fuera de la escuela. | — |
| 5 | autenticidad | 2 | El tema y los datos de un proyecto real, no fabricados para enseñar, son el núcleo de la tarea. Aunque no se cita una fuente explícita, se toma como cierta la procedencia declarada. | — |
| 6 | contexto | 2 | El contexto determina qué referentes elegir. También es necesario para juzgar si la comparación se entiende y si cuadra con lugares conocidos. | — |
| 7 | ciclo | 2 | Resolver la tarea obliga a recorrer el ciclo completo: comprender la hectárea, elegir y medir un referente, matematizar como razón de áreas y calcular. Luego hay que volver a la situación para formular la comparación y contrastarla. | — |
| 8 | validacion | 2 | Existe evidencia independiente, no usada al construir el modelo, para contrastarlo: superficies oficiales de parques y mediciones del patio o la cancha. | — |
| 9 | nivel | 2 | Se requiere resta, área de rectángulos, conversión de unidades y división o proporcionalidad, todo dentro de las herramientas de P. El contexto se vuelve cercano mediante referentes del colegio y del barrio. | — |
| 10 | autodiferenciacion | 2 | El piso es accesible: restar y contar cuántas canchas caben. El techo es alto: varias comparaciones combinadas, el lado de un cuadrado equivalente o una escala sobre un mapa del barrio. | — |
| 11 | fecundidad | 2 | Las comparaciones de distintos grupos pueden contrastarse según su precisión y comprensibilidad. Esto abre preguntas sobre forma frente a superficie y sobre los límites de cada referente. | — |
| 12 | recursos | 2 | La información necesaria está dada o es obtenible a solicitud y mediante medición. R3 menciona posibles referentes, pero el enunciado ya orienta a usar lugares del colegio y no revela el modelo de comparación, así que no se considera sobreorientación. | — |
| | **Total** | **24/24** | | |

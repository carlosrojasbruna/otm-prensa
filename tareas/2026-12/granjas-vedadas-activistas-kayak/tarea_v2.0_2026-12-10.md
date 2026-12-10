# ¿Cuánto se les cierra el camino a los activistas?

Tarea `2026-12-granjas-vedadas-activistas-kayak-v2` · versión 2 · 2026-12-10 · nivel P · 2 sesiones de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-granjas-vedadas-activistas-kayak-v2
titulo: ¿Cuánto se les cierra el camino a los activistas?
estado: verificada
version: 2
fecha: '2026-12-10'
noticia:
  noticia_id: 2026-12-07-guardian-salmon-farming-firms-in-scotland-accused
  medio: The Guardian
  titulo: Salmon-farming firms in Scotland accused of using legal ‘bullyboy tactics’
  fecha: '2026-12-07'
  url: https://www.theguardian.com/environment/2026/dec/07/salmon-fish-farming-multinationals-scotland-accused-using-legal-bullyboy-tactics
  resumen_propio: Dos grandes empresas de cultivo de salmón en Escocia intentan prohibir a dos activistas subir a sus instalaciones, que ellos recorren en kayak para filmar peces enfermos y piojos de mar. Las organizaciones de derechos civiles lo denuncian como una táctica para callar críticas. La nota reúne datos sobre granjas, mortalidad y parásitos.
  cifras_usadas:
  - valor: 208
    unidad: granjas de peces
    que_es: Número total de granjas piscícolas en Escocia
    localizador:
      fuente: noticia
      ubicacion: párrafo 97
  - valor: 46
    unidad: granjas de peces
    que_es: Granjas de Mowi en Escocia de las que Staniford fue prohibido acceder tras la acción de 2024
    localizador:
      fuente: noticia
      ubicacion: párrafo 105
  - valor: 11
    unidad: sitios
    que_es: Sitios adicionales que Mowi busca incluir en la prohibición, comprados desde 2024
    localizador:
      fuente: noticia
      ubicacion: párrafo 113
  - valor: 15 metres
    unidad: metros
    que_es: Distancia de exclusión que Bakkafrost pide fijar alrededor de todas sus granjas
    localizador:
      fuente: noticia
      ubicacion: párrafo 109
nivel_principal: P
variantes:
  abajo: null
  arriba: S
area: medio_ambiente
contenidos_matematicos:
- fracciones y porcentajes simples
- gráfico de barras
- medición y unidades de longitud
- estimación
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
Dos activistas recorren en kayak las granjas de salmón de Escocia para filmar peces enfermos y parásitos. Una empresa, Mowi, consiguió que a uno de ellos se le prohibiera subir a bordo de 46 granjas de peces, y ahora pide extender esa prohibición a 11 sitios más que compró después. Esa prohibición no fija ninguna distancia: se refiere a subir a las instalaciones. Otra empresa, en cambio, pide que se fije una distancia de exclusión de 15 metros alrededor de todas sus granjas. En total, Escocia tiene 208 granjas de peces. Ustedes son un equipo de periodistas escolares y quieren explicar qué tan limitado quedaría el trabajo de los activistas con estas medidas. Decidan qué van a medir, cómo lo van a calcular y cómo podrían comprobar sus conclusiones. Pueden pedir información adicional.
```

```text foto_descripcion
Dibujo de un kayak pequeño y una línea punteada alrededor de una jaula circular de peces, que representa la distancia de exclusión.
```

### 1.1 Variante hacia abajo

No hay.

### 1.2 Variante hacia arriba (tramo S)

Se quita la ayuda de elegir una sola medida y se exige comparar al menos dos escenarios con distinto denominador (con y sin los sitios nuevos dentro del total) y estimar con un supuesto razonado qué parte de las granjas afectaría la distancia de exclusión de la segunda empresa, sin mezclarla con la prohibición de subir a bordo. Se pide además comparar modelos y analizar qué pasa si cambian los supuestos. El contexto es el mismo.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de partida que el grupo ya tiene en el enunciado | Escocia tiene 208 granjas de peces. A uno de los activistas se le prohibió subir a bordo de 46 granjas de Mowi, y la empresa pide extender esa prohibición a 11 sitios adicionales; esa prohibición no incluye una distancia de exclusión. Otra empresa pide una distancia de exclusión de 15 metros alrededor de todas sus granjas. | de_entrada | P1-MRS | noticia, párrafo 97, párrafo 105, párrafo 109 y párrafo 113 |
| R2 | Información sobre el total de granjas | Supuesto del escenario: no se sabe si los sitios comprados después ya figuran dentro del total de granjas de Escocia. | a_solicitud | P2-RM | supuesto del escenario |
| R3 | Información sobre la segunda empresa | Supuesto del escenario: el número de granjas que tiene la segunda empresa no se conoce; el grupo puede estimarlo o dejar esa parte fuera de su análisis. | a_solicitud | P2-RM | supuesto del escenario |
| R4 | Tamaño de lo que los activistas quieren filmar | Supuesto del escenario: un piojo de mar es mucho más pequeño que una moneda y solo se distingue con claridad de cerca. | a_solicitud | P3-MM | supuesto del escenario |
| R5 | Posibilidad de una prueba de campo | Supuesto del escenario: el equipo puede medir en el patio la distancia de exclusión con huincha o pasos y probar con un celular qué detalles se distinguen al filmar un objeto pequeño desde esa distancia. | a_solicitud | P6-VAL | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Entender quién pide qué y distinguir dos medidas distintas: una prohibición de subir a bordo de ciertas granjas (sin distancia) y una distancia mínima de exclusión para las granjas de otra empresa. | Explican con sus palabras la diferencia entre no poder subir a una granja y no poder acercarse a menos de cierta distancia. | B12 |
| P2-RM Simplificar | Decidir qué se mide (parte de las granjas a las que no puede subir, cambio antes y después de la ampliación, o distancia de filmación) y acordar si los sitios nuevos están dentro del total. | Lista de supuestos acordados, por ejemplo, que los sitios nuevos se suman a los 46 y que cada medida se analiza por separado. | B23 |
| P3-MM Matematizar | Representar la prohibición de subir como una parte de un todo (fracción o porcentaje) y la distancia de exclusión como una comparación de distancias. | Esquema o expresión que relaciona las granjas a las que no puede subir con el total y, aparte, los 15 metros con lo que se alcanza a filmar. | B34 |
| P4-WM Trabajar | Calcular fracciones o porcentajes de forma aproximada y construir un gráfico de barras antes y después de la ampliación. | Cálculos con redondeo, tabla y gráfico de barras con rótulos. | B45 |
| P5-INT Interpretar | Interpretar si la parte afectada es mucha o poca y qué significa para el trabajo de filmar: no poder subir a una granja no impide por sí solo filmar desde el agua, mientras que una distancia de exclusión sí condiciona cuánto se ve. | Frase de conclusión con el valor obtenido, la diferencia entre las dos medidas y sus límites (no se consideran granjas de otras empresas ni otros activistas). | B56 |
| P6-VAL Validar | Contrastar con una medición propia: medir la distancia en el patio y filmar un objeto pequeño para ver si desde allí se distingue lo que interesa. | Registro de la prueba en el patio (distancia, video, observación) y comparación con lo supuesto al modelar. | B67 |
| P7-EXP Exponer | Elegir cómo mostrar al curso el efecto de las medidas (gráfico, titular y explicación de supuestos). | Afiche o presentación con el gráfico, el porcentaje, el supuesto principal y el resultado de la prueba. | — |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Los 11 sitios nuevos se suman a las 46 granjas a las que el activista no puede subir y no se cuentan dos veces.
- El total de 208 granjas incluye o no los sitios nuevos; el grupo lo declara y lo prueba en dos escenarios.
- Las granjas son comparables entre sí para efectos de vigilancia (todas valen igual).
- La prohibición de subir a bordo y la distancia de exclusión de 15 metros son medidas distintas, de empresas distintas, y se analizan por separado sin sumarlas.
- La distancia de filmación necesaria para distinguir parásitos pequeños puede probarse con un objeto pequeño y un celular.

### Solución de referencia

1) Granjas a las que hoy no puede subir: 46 de 208, es decir 46 ÷ 208 ≈ 22,1 %. 2) Con la ampliación pedida por Mowi: 46 + 11 = 57 granjas, 57 ÷ 208 ≈ 27,4 %; si los sitios nuevos no estaban en el total, 57 ÷ 219 ≈ 26,0 %. 3) Comparar antes y después con un gráfico de barras: aumento de unos 5 puntos porcentuales. 4) Distinguir la otra medida: la prohibición de Mowi no fija distancia (no puede subir, pero podría filmar desde el agua), mientras que la distancia de exclusión de 15 metros pedida por la otra empresa limita cuánto puede acercarse el kayak. Medir en el patio los 15 metros y filmar un objeto pequeño para decidir si desde ahí se ven los detalles buscados. 5) Concluir con ambas ideas por separado: una parte de las granjas queda cerrada para subir a bordo y, en las granjas con distancia de exclusión, la calidad de las imágenes puede verse limitada.

**Resultado.** Cerca de uno de cada cuatro sitios (alrededor de 27 %) quedaría cerrado para subir a bordo tras la ampliación, frente a cerca de 22 % hoy. Esa prohibición no fija una distancia. Respecto de la distancia de exclusión de 15 metros, la conclusión depende de la prueba de filmación del grupo y de qué detalle consideren necesario ver.

**Rango aceptable.** Entre 26 % y 28 % de granjas a las que no puede subir tras la ampliación según el denominador elegido (208 o 219); 22 % antes. La conclusión sobre la distancia es válida si está respaldada por la prueba de campo y por un criterio explícito de qué detalle se quiere filmar, y si no mezcla las dos medidas.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Porcentaje de granjas a las que no puede subir | P | Fracción (46 + 11) sobre 208 convertida a porcentaje | ≈ 27,4 % de las granjas |
| R2 | Comparación antes y después con gráfico de barras | P | Dos barras: 46 de 208 frente a 57 de 208, con diferencia en puntos porcentuales | De ≈ 22,1 % a ≈ 27,4 %, es decir unos 5 puntos más |
| R3 | Prueba de distancia de filmación | P | Medición en el patio de la distancia de exclusión y filmación de un objeto pequeño, con comparación del detalle visible | Conclusión cualitativa y medida sobre si la distancia permite distinguir lo que interesa, separada de la prohibición de subir a bordo |
| R4 | Escenarios con distinto denominador | S | Comparar 57 ÷ 208 y 57 ÷ 219 y estimar con un supuesto razonado cuántas granjas alcanzaría la distancia de exclusión de la otra empresa, sin sumarlas a las prohibidas para subir | Rango de porcentajes de granjas cerradas para subir, de ≈ 26 % a ≈ 27 %, y un segundo valor aparte para la distancia de exclusión según el supuesto |

### Modelo inadecuado (RX)

Dividir solo 11 entre 208 y concluir que la medida afecta a cerca de 5 % ignora las 46 granjas a las que ya no podía subir; subestima el efecto total. Sumar 46 + 11 + 15 mezcla granjas con metros. Tratar los 15 metros como si fueran parte de la prohibición de Mowi confunde dos medidas de empresas distintas: la de Mowi no fija distancia.

### Evidencia de validación (independiente del modelo)

Medición simple e independiente después de modelar: el grupo mide en el patio la distancia de exclusión de 15 metros con huincha o pasos y filma con un celular un objeto pequeño, para comprobar si a esa distancia se distingue el detalle que los activistas quieren registrar. Este dato no se usa para calcular la fracción de granjas a las que no puede subir.

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | La situación plantea una necesidad real: explicar cuánto se restringe el trabajo de los activistas. No se entrega ninguna regla, fórmula ni modelo para cuantificar esa limitación. | — |
| 2 | abierta | 2 | La pregunta no prescribe el procedimiento y deja al grupo la elección de qué medir. Admite varios modelos defendibles: proporción de granjas vetadas, área de exclusión o alcance de filmación. | — |
| 3 | decisiones | 2 | Resolver exige varias decisiones: si los 11 sitios están dentro de las 208 granjas (R2), estimar u omitir las granjas de la segunda empresa (R3) y elegir qué indicador de limitación usar. Además se puede solicitar información. | — |
| 4 | realismo | 2 | Es una situación existente fuera de la escuela, con una empresa salmonera identificada y prohibiciones concretas. No es un encuadre forzado para insertar un cálculo. | — |
| 5 | autenticidad | 2 | El tema y las cifras del caso (Mowi, 46 granjas, 11 sitios, 208 granjas, 15 metros) son componentes extraescolares que forman el núcleo de la tarea. Queda una duda: la tarea no declara explícitamente su fuente periodística, aunque los datos corresponden a un caso real identificable. | — |
| 6 | contexto | 2 | El contexto condiciona las decisiones: la diferencia entre la prohibición de abordar y la distancia de exclusión, y la necesidad de filmar de cerca piojos pequeños (R4). También es indispensable para interpretar qué tan limitado queda el trabajo. | — |
| 7 | ciclo | 2 | Resolver obliga a recorrer todas las fases: comprender las dos medidas, elegir qué medir, matematizar con proporciones o distancias, calcular, interpretar la limitación y comprobar. El enunciado no deja hecha ninguna fase. | — |
| 8 | validacion | 2 | Existe evidencia independiente: una medición y una prueba de filmación que no se usaron para construir el modelo. Con ellas se contrasta si 15 metros impiden realmente filmar parásitos. | — |
| 9 | nivel | 2 | El contexto de la salmonicultura es pertinente para estudiantes chilenos y el lenguaje explica los términos clave. La matemática requerida (porcentajes simples, proporciones, medición y unidades) corresponde a las herramientas del nivel P. | — |
| 10 | autodiferenciacion | 2 | El piso es accesible: contar granjas vetadas o calcular una fracción de 208. El techo es alto: comparar ambas medidas, considerar si los 11 sitios están incluidos, estimar las granjas de la segunda empresa y vincular la distancia con la capacidad de filmar. | — |
| 11 | fecundidad | 2 | Los distintos supuestos e indicadores producen resultados comparables entre grupos. Además abren preguntas sobre qué medida limita más y sobre los límites de cada modelo. | — |
| 12 | recursos | 2 | La información necesaria está en el enunciado o se entrega a solicitud. Lo desconocido puede estimarse o acotarse, y ningún recurso revela el modelo de solución. R5 sugiere una forma de comprobar, pero no la estructura del cálculo. | — |
| | **Total** | **24/24** | | |

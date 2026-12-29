# ¿Cuánto camino lleva la renovación de Tottus?

Tarea `2026-12-avance-remodelacion-tiendas` · versión 1 · 2026-12-28 · nivel P · 1 sesión de 90 min. Licencia CC BY-NC-SA 4.0. Generado desde `tarea` (JSON, fuente de verdad).

```yaml frontmatter
id: 2026-12-avance-remodelacion-tiendas
titulo: ¿Cuánto camino lleva la renovación de Tottus?
estado: verificada
version: 1
fecha: '2026-12-28'
noticia:
  noticia_id: 2026-12-28-latercera-tottus-detalla-que-invertira-us-50
  medio: La Tercera
  titulo: "Tottus detalla que invertirá US$50 millones\tpara la “transformación” de sus 71 locales"
  fecha: '2026-12-28'
  url: https://www.latercera.com/pulso/noticia/tottus-detalla-que-invertira-us50-millones-para-la-transformacion-de-sus-71-tiendas/
  resumen_propio: Una cadena de supermercados anuncia un desembolso para renovar sus locales hasta 2028. Ya ha reformado 24 de sus 71 tiendas, con una distribución nueva, más productos frescos y un foco en el trato cercano al cliente. El plan también incorpora mejoras de menor impacto ambiental, como reemplazar gases refrigerantes y usar iluminación LED.
  cifras_usadas:
  - valor: US$50 millones
    unidad: dólares estadounidenses
    que_es: Monto que la cadena proyecta invertir en la renovación de sus tiendas hasta 2028
    localizador:
      fuente: noticia
      ubicacion: párrafo 1
  - valor: 71
    unidad: locales
    que_es: Cantidad total de locales que forman parte del plan de transformación
    localizador:
      fuente: noticia
      ubicacion: párrafo 2
  - valor: 24 tiendas
    unidad: tiendas remodeladas
    que_es: Número de tiendas ya remodeladas a la fecha del anuncio
    localizador:
      fuente: noticia
      ubicacion: párrafo 3
  - valor: US$7 millones
    unidad: dólares estadounidenses
    que_es: Inversión ya realizada en las tiendas remodeladas (superior a esta cifra)
    localizador:
      fuente: noticia
      ubicacion: párrafo 3
nivel_principal: P
variantes:
  abajo: null
  arriba: S
area: economia
contenidos_matematicos:
- fracciones y porcentajes simples
- comparación de razones
- gráfico de barras
- estimación frente a la mitad
tiempo_estimado: 1 sesión de 90 min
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
    validacion: 1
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
Tottus, una cadena de supermercados, anunció que renovará sus locales con otra distribución, más productos frescos y mejoras que cuidan más el ambiente, como luces LED. Son 71 locales en total y ya remodeló 24 tiendas. En ellas ha gastado más de 7 millones de dólares, y para todo el plan proyecta invertir 50 millones de dólares. Imaginen que trabajan en el equipo de comunicaciones de la cadena y deben preparar un gráfico o un mensaje corto para los clientes que cuente cuánto ha avanzado el plan. ¿Cómo mostrarían el avance? ¿Dirían que van a menos de la mitad, a la mitad o a más de la mitad del camino? Justifiquen su elección. Pueden pedir información adicional.
```

```text foto_descripcion
Ícono de una barra de progreso parcialmente llena junto a una tienda con un cartel de 'renovación'.
```

### 1.1 Variante hacia abajo

No hay.

### 1.2 Variante hacia arriba (tramo S1)

Se pide además relacionar el avance en tiendas con el avance en dinero mediante una razón, proyectar cuánto dinero se usaría si el gasto por tienda se mantuviera y comparar dos escenarios de costo para las tiendas que faltan, sin entregar el procedimiento.

## 2. Datos y recursos no reveladores

| Recurso | Qué es | Contenido | Disponibilidad | Fase que alimenta | Fuente |
|---|---|---|---|---|---|
| R1 | Datos de partida de la noticia, tal como están en el enunciado | Locales en total: 71. Tiendas ya remodeladas: 24. Gasto ya hecho en ellas: más de 7 millones de dólares. Inversión proyectada para todo el plan: 50 millones de dólares. | de_entrada | P1-MRS | noticia, párrafo 1; noticia, párrafo 2; noticia, párrafo 3 |
| R2 | Aclaración sobre qué incluye el monto total proyectado | Supuesto del escenario: el monto total proyectado incluye lo que ya se gastó en las tiendas remodeladas. | a_solicitud | P2-RM | supuesto del escenario |
| R3 | Información sobre quién leerá el mensaje | Supuesto del escenario: el mensaje lo verán clientes de cualquier edad en el sitio web y en los locales, y debe entenderse de un vistazo, sin términos técnicos. | a_solicitud | P7-EXP | supuesto del escenario |

Los recursos `de_entrada` están incorporados en el enunciado. Ningún recurso contiene el modelo, la regla ni la estructura de la solución.

## 3. Mapa a priori del ciclo

| Fase | Decisión o actividad esperable | Evidencia observable | Bloqueo probable |
|---|---|---|---|
| P1-MRS Comprender | Entender que 'avance' puede medirse de más de una forma y que deben decidir cuál mostrar. | Anotan al menos dos formas posibles de medir el avance (tiendas y dinero). | — |
| P2-RM Simplificar | Decidir qué datos comparar, si el total incluye lo gastado y cómo tratar 'más de 7 millones'. | Lista de supuestos del grupo y solicitud de información adicional. | B12 |
| P3-MM Matematizar | Expresar cada avance como parte del total (fracción o porcentaje) para poder compararlos. | Fracciones planteadas, 24 de 71 y 7 de 50, con su unidad. | B23 |
| P4-WM Trabajar | Calcular los porcentajes aproximados y compararlos con la mitad. | Cálculos o estimaciones escritos, por ejemplo 24 frente a la mitad de 71. | B34 |
| P5-INT Interpretar | Interpretar la diferencia: el avance en tiendas es mayor que el avance en dinero, y decidir qué significa para el mensaje. | Frase que explica la diferencia con palabras del contexto (por ejemplo, tiendas que podrían costar más). | B45 |
| P6-VAL Validar | Revisar si el mensaje no engaña y probarlo con otras personas o contra un segundo cálculo (por ejemplo, estimar con una proyección del gasto por tienda). | Anotan los resultados de la prueba del mensaje y los ajustes hechos. | B56 |
| P7-EXP Exponer | Presentar el gráfico de barras o mensaje final, justificando la medida elegida. | Gráfico con títulos y escala, más una frase de comunicación para el cliente. | B67 |

## 4. Espacio de soluciones

> Para docentes, evaluador y simulador-codificador; **no** se entrega a estudiantes.

### Supuestos necesarios

- Tomar 'más de 7 millones de dólares' como al menos 7 millones.
- Decidir si el monto total proyectado incluye lo ya gastado.
- Elegir una medida principal de avance (tiendas, dinero o ambas) y justificarla.
- Las 24 tiendas remodeladas son parte de los 71 locales.

### Solución de referencia

1) Avance en tiendas: 24 de 71 ≈ 0,34, es decir, cerca de 34 % (un poco más de un tercio; menos de la mitad, pues la mitad sería 35,5). 2) Avance en dinero: 7 de 50 = 0,14, es decir, al menos 14 % (menos de la mitad, pues la mitad sería 25). 3) Dibujar un gráfico de barras con ambos porcentajes. 4) Interpretar: el plan va a menos de la mitad en ambas medidas, pero el dinero avanza más lento que las tiendas, lo que sugiere que las tiendas que faltan serían más caras o que el gasto restante incluye otros ítems. 5) Redactar un mensaje honesto: 'Llevamos cerca de un tercio de las tiendas remodeladas, con un avance menor del presupuesto'.

**Resultado.** El plan va a menos de la mitad en ambas medidas: cerca de 34 % en tiendas y al menos 14 % en dinero, por lo que el mensaje debería decir 'cerca de un tercio' y aclarar la diferencia entre tiendas y dinero.

**Rango aceptable.** Tiendas: entre 33 % y 34 %. Dinero: desde 14 % hacia arriba, según cuánto más que 7 millones hayan gastado. Cualquier conclusión coherente con 'menos de la mitad' y con una medida de avance justificada es válida.

### Rutas

| Ruta | Nombre | Nivel | Modelo | Resultado |
|---|---|---|---|---|
| R1 | Avance por tiendas | P | Fracción 24 de 71 convertida en porcentaje aproximado y comparada con la mitad (35,5). | Cerca de 34 %, alrededor de un tercio: menos de la mitad. |
| R2 | Avance por dinero | P | Fracción 7 de 50 convertida en porcentaje y comparada con la mitad (25). | Al menos 14 %, bastante menos de la mitad. |
| R3 | Gráfico de barras comparativo | P | Barras con ambos porcentajes sobre la misma escala de 0 a 100 %, mensaje basado en la comparación. | Las barras muestran que el avance en tiendas supera al avance en dinero; el mensaje explica la diferencia. |
| R4 | Proyección del gasto por tienda | S1 | Costo por tienda ya hecha (7 ÷ 24 ≈ 0,29) multiplicado por 71 locales y comparado con 50. | Unos 20,7 millones frente a 50 proyectados; si las pendientes costaran lo mismo, el dinero avanzaría al mismo ritmo que las tiendas (34 %), pero no es lo que ocurre. |

### Modelo inadecuado (RX)

Restar lo que falta de cada cantidad (47 tiendas y 43 millones de dólares) y concluir que 'falta casi lo mismo' compara números de magnitudes distintas sin considerar el total de cada una; no mide el avance relativo, y oculta que el avance en tiendas (cerca de 34 %) y en dinero (al menos 14 %) son muy diferentes.

### Evidencia de validación (independiente del modelo)

Dato independiente posterior: el siguiente informe público de avance de la cadena (tiendas remodeladas y monto acumulado) permite ver si los porcentajes de tiendas y de dinero se acercan, tal como lo interpretó el grupo. Además, pueden probar el gráfico con otras personas del curso y revisar si lo entienden igual (medición simple de comprensión).

## 5. Rúbrica aplicada (RUB01)

| # | Criterio | Puntaje | Justificación | Mejora mínima si < 2 |
|---|---|---|---|---|
| 1 | genuino | 2 | La tarea plantea una necesidad comunicativa real y no entrega regla ni modelo: quien la resuelve debe decidir qué significa «avance» (tiendas o dinero). La pregunta por la mitad orienta la conclusión, pero no fija el procedimiento. | — |
| 2 | abierta | 2 | Hay varios caminos defendibles: medir por locales (24/71), por dinero (7/50) o combinar ambos, y representarlo con distintos gráficos o mensajes. La segunda pregunta pide una conclusión, no prescribe el método. | — |
| 3 | decisiones | 2 | Resolver la tarea exige seleccionar el indicador y decidir cómo tratar el «más de» 7 millones. También hay que suponer o solicitar si el total incluye lo gastado (R2) y quién leerá el mensaje (R3). | — |
| 4 | realismo | 2 | Se trata de un plan real de una empresa existente. Comunicar su avance a los clientes es una situación plausible fuera de la escuela. | — |
| 5 | autenticidad | 2 | Las cifras de la noticia (71 locales, 24 remodeladas, 7 y 50 millones) son el núcleo de la tarea. Es un componente auténtico integrado de manera sustantiva. | — |
| 6 | contexto | 2 | El contexto condiciona qué indicador elegir y cómo representarlo para el público. También es necesario para juzgar si el mensaje es honesto y comprensible. | — |
| 7 | ciclo | 2 | Responder obliga a recorrer el ciclo completo: comprender el plan, elegir qué medir, expresar el avance como fracción o porcentaje y calcularlo. Luego hay que volver a la situación para formular y justificar un mensaje para clientes. | — |
| 8 | validacion | 1 | Disponible queda sobre todo contrastar los dos indicadores entre sí y juzgar la plausibilidad del mensaje. Dudo entre 1 y 2, porque una actualización pública posterior del plan serviría de evidencia independiente, pero la tarea no la hace accesible; asigno el menor. | — |
| 9 | nivel | 2 | Un supermercado y un mensaje para clientes son comprensibles para 10–12 años. Comparar con la mitad, calcular fracciones o porcentajes y hacer una barra de progreso son herramientas esperables en P según MAR03. | — |
| 10 | autodiferenciacion | 2 | El piso es bajo: basta comparar 24 con la mitad de 71. La tarea admite soluciones más sofisticadas, como porcentajes, comparar avance por locales y por dinero, o notar que 7 millones en 24 tiendas no proyecta 50 millones en 71. | — |
| 11 | fecundidad | 2 | Las distintas elecciones (locales frente a dinero) permiten comparar mensajes y discutir cuál es más honesto. También abren preguntas nuevas, como por qué el costo por tienda no explica el total proyectado o cuándo se llegará a la mitad. | — |
| 12 | recursos | 2 | La información necesaria está en el enunciado o se puede solicitar (R2, R3). Ningún material indica qué indicador usar ni cómo calcular el avance. | — |
| | **Total** | **23/24** | | |

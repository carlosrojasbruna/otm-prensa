# Guía docente · Un equipo para vigilar a los contactos

Tarea `2026-12-equipo-seguimiento-contactos` · guía versión 1 · 2026-12-22. Licencia CC BY-NC-SA 4.0. Generado desde `guia` (JSON, fuente de verdad).

## 0. Ficha

| Campo | Valor |
|---|---|
| Título | Un equipo para vigilar a los contactos |
| Noticia | Deutsche Welle (español), «Detectan en China tres casos de coronavirus MERS, incluido uno mortal», 2026-12-21, https://www.dw.com/es/detectan-en-china-tres-casos-de-coronavirus-mers-incluido-uno-mortal/a-80270466?maca=spa-rss-sp-cyt-1012-rdf |
| Nivel principal | P |
| Variantes | S |
| Contenidos | multiplicación y división; proporcionalidad directa; estimación; unidades de tiempo |
| Tiempo | 2 sesiones de 90 min |
| Puntaje RUB01 | 24/24 |
| Versión y fecha | v1 · 2026-12-22 |
| Cambios | rev. de la guía: correcciones de la revisión humana 2 (Carlos Rojas Bruna): ruta de E2 y validación de E3 según sus trazas. |

## 1. Meta de la clase (C1)

Observar si el grupo decide por sí mismo qué supuestos necesita para dimensionar un equipo de llamadas diarias a los 367 contactos estrechos (tiempo por llamada, horas efectivas de la jornada, periodo de vigilancia, reintentos), si arma un modelo coherente con ellos y si lo contrasta con una medición propia antes de proponer una dotación.

**Contenido.** Multiplicación y división, proporcionalidad directa, estimación y unidades de tiempo (minutos y horas), con redondeo hacia arriba en un contexto de salud pública.

**Subcompetencias de modelación.**

- Comprender la situación y decidir si el dato de los 14 días sin viajes sirve para elegir el periodo de vigilancia (P1-MRS)
- Simplificar: estimar tiempo por llamada, horas efectivas y tratamiento de reintentos, y justificar cada valor (P2-RM)
- Matematizar: convertir tiempo por llamada y jornada en llamadas por persona al día y relacionarlo con los contactos (P3-MM)
- Trabajar con la división y el redondeo hacia arriba (P4-WM)
- Interpretar el resultado como dotación de personas y reparto de contactos (P5-INT)
- Validar con una llamada simulada cronometrada y con un segundo cálculo con otro tiempo (P6-VAL)
- Comunicar un plan con supuestos y un rango de escenarios (P7-EXP)

**Meta social.** Trabajo cooperativo en grupos pequeños, con verbalización de los supuestos y de las razones de cada decisión, como se haría al preparar una propuesta para una jefa.

**Evidencia que se recoge.**

- Explicación oral o escrita de qué debe hacer el equipo cada día y por cuánto tiempo (P1-MRS)
- Hoja de supuestos con valores elegidos y justificados, y registro de si el grupo solicitó las tarjetas de condiciones de trabajo (P2-RM)
- Expresión o esquema del tipo 'llamadas por día divididas por llamadas por persona' (P3-MM)
- Tabla o cuenta con redondeo hacia arriba del número de personas (P4-WM)
- Frase con el número de personas y el reparto de contactos por persona (P5-INT)
- Comparación entre el tiempo estimado y el medido en la llamada simulada, y segundo cálculo con otro valor (P6-VAL)
- Informe breve con tabla de escenarios y recomendación a la jefa (P7-EXP)

## 2. Análisis a priori del espacio de soluciones (C2)

### Rutas

| Ruta | Nombre | Nivel | Modelo |
|---|---|---|---|
| R1 | Llamadas por persona y división | P | Contactos divididos por llamadas que hace una persona en una jornada, con redondeo hacia arriba. |
| R2 | Ensayo y error con tabla | P | Tabla que suma personas hasta cubrir los contactos, usando las llamadas por persona al día. |
| R3 | Tres escenarios de tiempo por llamada | P | Repetir el cálculo con llamadas cortas, medianas y largas para dar un rango. |
| R4 | Fórmula con reintentos | S1 | N igual al redondeo hacia arriba de contactos por tiempo por llamada dividido entre minutos de jornada, con un porcentaje de reintentos y análisis de sensibilidad. |

### Modelo inadecuado (RX: dividir los 367 contactos entre los 14 días para saber cuántos contactos llamar cada día, y calcular el equipo con ese número (cerca de 26 llamadas diarias).)

Reparte los contactos entre los días como si cada uno se llamara una sola vez, pero el seguimiento exige llamar a todos los contactos cada día; subestima enormemente las llamadas diarias y deja a la mayoría sin control.

### Solución de referencia

1) Elegir tiempo por llamada, por ejemplo diez minutos. 2) Elegir horas efectivas de llamadas por jornada, por ejemplo seis. 3) Llamadas por persona al día: seis por hora por seis horas, treinta y seis. 4) Personas necesarias: 367 dividido por 36, cerca de 10,2, se redondea hacia arriba a 11. 5) Llamadas totales en 14 días: 367 por 14, es decir 5.138; jornadas-persona: 11 por 14, es decir 154. 6) Repetir con tiempos distintos y con reintentos. 7) Extensiones: ¿qué pasa si aparecen más contactos cada día? ¿Y si algunos dejan de ser vigilados tras el periodo? ¿Y en otra ciudad? Resultado: Con diez minutos por llamada y seis horas efectivas de llamadas, se necesitan 11 personas por día (cerca de 5.138 llamadas en catorce días).

**Rango aceptable.** Entre 6 personas (llamadas de cinco minutos) y 16 personas (llamadas de quince minutos); con reintentos pueden subir una o dos personas. Cualquier valor es válido si sus supuestos están explícitos y la cuenta es coherente.

### Barreras anticipadas por fase

| Fase | Barrera |
|---|---|
| P1-MRS | Es fácil entender el seguimiento como repartir los 367 contactos a lo largo de los días, en vez de llamar a todos cada día. Esa lectura lleva al modelo inadecuado de dividir los contactos entre los 14 días, que da cerca de 26 llamadas diarias y deja a la mayoría sin control. También puede costar decidir si el dato de los 14 días sin viajes sirve para elegir el periodo de vigilancia, o tomarlo sin cuestionarlo (bloqueo B12). |
| P2-RM | El enunciado no da el tiempo por llamada ni las horas de trabajo. Algunos grupos pueden sentir que falta información y no estimar, o usar todo el horario de oficina como si fuera tiempo de llamadas. También pueden olvidar los reintentos y no pedir las tarjetas de condiciones de trabajo ni de cómo es una llamada (bloqueo B23). |
| P3-MM | Pasar de minutos por llamada a llamadas por persona en una jornada exige cambiar de unidad de tiempo (minutos a horas) y decidir qué se divide por qué. Puede aparecer una cuenta sin sentido o una operación que mezcla contactos, días y personas (bloqueo B34). |
| P4-WM | La división de contactos entre llamadas por persona no da un número exacto. Algunos grupos pueden detenerse en el decimal o redondear al entero más cercano y quedar con llamadas sin cubrir. Con ensayo y error en tabla puede haber errores de arrastre al sumar personas (bloqueo B45). |
| P5-INT | Cuesta leer el resultado como una dotación real: no se contrata media persona, y el número de personas debe traducirse en un reparto de contactos. Algunos grupos pueden dar el número sin decir cómo se reparten los contactos (bloqueo B56). |
| P6-VAL | Validar puede reducirse a repetir la cuenta, sin medir. Si el grupo recurre a la llamada simulada, puede ignorar la diferencia entre el tiempo supuesto y el medido, o no rehacer el cálculo ni comprobar que las llamadas diarias caben en la jornada de cada persona (bloqueo B67). |
| P7-EXP | Es probable que el informe entregue un solo número sin los supuestos que lo sostienen ni un rango según el tiempo por llamada, aunque la propuesta pide justificar lo supuesto. No hay bloqueo de transición previsto en esta fase. |

## 3. Organización (C3, C4, C7)

| Momento | Tiempo | Qué hacen los estudiantes | Qué hace el docente |
|---|---|---|---|
| Comprensión y trabajo grupal (sesión 1) | 60 min | Leen el enunciado y explican con sus palabras qué debe hacer el equipo cada día y por cuánto tiempo. Deciden si el dato de los 14 días les sirve. Estiman y anotan sus supuestos (tiempo por llamada, horas efectivas, reintentos). Eligen una ruta de cálculo y obtienen una primera propuesta de personas. Pueden pedir información adicional, como las tarjetas de condiciones de trabajo o de cómo es una llamada. | Entrega el enunciado sin el task_space y tiene a mano las tarjetas a solicitud, que solo entrega si el grupo las pide. Circula, escucha y diagnostica con preguntas del tipo '¿qué han hecho hasta ahora?' y '¿qué suponen y por qué?'. No interviene todavía. Anota qué ruta usa cada grupo (R1, R2, R3) y en qué fase se traba. |
| Puesta en común (sesión 1) | 30 min | Dos o tres grupos con supuestos o rutas distintas presentan su propuesta y sus supuestos. El resto compara qué decidió cada grupo y por qué sus números difieren. | Elige qué grupos presentan, de modo que se vean rutas y supuestos distintos. Si algún grupo usó el reparto de los contactos entre los días, lo incluye para que la clase compare qué hace el equipo en un día concreto. Modera la comparación sin validar ni descartar ningún resultado y sin dar la solución de referencia. |
| Comprensión y trabajo grupal (sesión 2): validación con llamada simulada y segundo cálculo | 45 min | Retoman sus supuestos y, si piden la posibilidad de practicar, hacen una llamada simulada entre compañeros y miden cuánto dura. Comparan el tiempo medido con el supuesto, comprueban que las llamadas diarias de su plan caben en la jornada de cada persona y recalculan con otro tiempo por llamada. Preparan el informe con tabla de escenarios. | Circula y diagnostica: pregunta qué midieron, qué cambió respecto de su supuesto y qué hicieron con la diferencia. Entrega la tarjeta de práctica solo si la solicitan. No interviene aún con ayudas. |
| Validación y cierre (sesión 2) | 45 min | Presentan el plan a la 'jefa' (la clase): número de personas, reparto de contactos, supuestos y rango según el tiempo por llamada. Cada grupo explica cómo cambió su resultado al validar y qué recomienda. | Organiza la presentación, pide justificar los supuestos y pregunta por la validación hecha. Cierra con una comparación de los rangos entre grupos, aclarando que distintos valores son válidos si los supuestos son explícitos y la cuenta es coherente. |

**Agrupamiento.** Grupos pequeños y estables durante las dos sesiones, para que haya conversación sobre los supuestos y cada integrante deba explicar sus decisiones. Se mantienen los mismos grupos para poder comparar el antes y el después de la validación.

**Roles.** Cada integrante asume un rol que rota entre sesiones: quien lee el enunciado y plantea las solicitudes de información, quien registra los supuestos y su justificación, quien calcula y quien cronometra y registra la llamada simulada. Todos deben poder explicar al curso la decisión del grupo.

**Producciones que se registran.**

- Hoja de supuestos con valores elegidos y su justificación
- Tabla o cuenta con el cálculo de personas y el redondeo hacia arriba
- Frase con el número de personas y el reparto de contactos por persona
- Registro de la llamada simulada con la comparación entre tiempo estimado y medido, y segundo cálculo con otro valor
- Informe breve con tabla de escenarios y recomendación a la jefa

**Tecnología.** Calculadora permitida en P4-WM para las operaciones. Cronómetro (de reloj o teléfono) para la llamada simulada en P6-VAL. Planilla o papel para ordenar la tabla de escenarios en P7-EXP. No se usa tecnología para elegir supuestos ni para decidir el modelo (P2-RM y P3-MM): esas decisiones las toma el grupo.

## 4. Escenarios simulados (C2, C6)

Derivados de las trazas del simulador; cada escenario cita las corridas que lo respaldan.

### E1 · ruta esperada

| Campo | Valor |
|---|---|
| Corridas | N4_VV_r1 |
| Perfil del grupo | Primaria (P), nivel N4, estilo VV. |
| Ruta observada | P1-MRS → P2-RM → P4-WM → P5-INT → P2-RM → P4-WM → P7-EXP → P6-VAL → P7-EXP |
| Supuestos que emergieron | llamar a los 367 contactos todos los días; 5 minutos por llamada; 6 horas de llamadas por persona al día; el sobrante de llamadas se usa para reintentos; cada persona llama siempre a los mismos contactos |
| Modelo al que llegaron | proporcional (división) |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El curso ve la ruta prevista: el grupo fija dos supuestos separados, tiempo por llamada y horas de llamadas, y de ellos obtiene las llamadas por persona antes de dividir los contactos y redondear hacia arriba. Al compararlo con E2, se nota que explicitar la jornada cambia la dotación aunque el tiempo por llamada sea el mismo. Su validación consiste en comprobar que la lista de cada persona cabe en la jornada y deja tiempo para reintentos. No cronometra una llamada simulada, y eso queda abierto para discutir.

**Extracto de diálogo simulado.**

> **Fran:** Yo también me imagino la sala, y supongamos que cada llamada dura unos 5 minutos y que cada persona trabaja unas 6 horas llamando. Con eso son 12 llamadas por hora, o sea 72 al día, ¿te parece?  
> **Cami:** Me parece, 72 llamadas al día por persona. Entonces 367 ÷ 72 da como 5,1, o sea que con 5 personas no alcanza y necesitamos 6, ¿no?  
> **Fran:** Sí, agreguemos eso. Y que cada uno llame siempre a los mismos contactos, así nadie se pierde: 62 llamadas × 5 min = 310 min, o sea unas 5 horas, y queda casi 1 hora para volver a llamar a los que no contestan. ¿Lo escribimos así para entregar?  

### E2 · llamadas por persona sin jornada explícita

| Campo | Valor |
|---|---|
| Corridas | N2_VV_r1, N1_VV_r1 |
| Perfil del grupo | Primaria (P), nivel N2, estilo VV, cuya ruta se muestra; y primaria (P), nivel N1, estilo VV, que llega al mismo tipo de modelo por otra ruta. |
| Ruta observada | P1-MRS → P2-RM → P4-WM → P6-VAL → P2-RM → P7-EXP → P5-INT → P4-WM → P7-EXP → P6-VAL |
| Supuestos que emergieron | 30 llamadas por persona al día; llamadas cortas de unos 5 minutos; 20 llamadas por persona al día; listas fijas: cada persona llama a los mismos contactos todos los días; el dato de los 14 días sin viajar no se usa |
| Modelo al que llegaron | división con redondeo |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** Ninguna corrida cayó en el modelo inadecuado previsto, el de repartir los contactos entre los días. El contraste útil es otro: estos grupos suponen directamente cuántas llamadas hace una persona al día, sin decir cuántas horas llama. Uno de ellos menciona llamadas de unos 5 minutos, igual que E1, y aun así llega a una dotación muy distinta. Comparar ambos escenarios muestra que un supuesto escondido, la jornada, mueve el resultado, y que la dotación solo se puede defender si cada supuesto queda escrito y justificado.

**Extracto de diálogo simulado.**

> **Fran:** Yo también me imagino el call center, pero con una lista pegada en cada escritorio. Podemos suponer que cada persona llama como a 30 al día, ¿te parece? Después hacemos 367 ÷ 30 con la calculadora.  
> **Cami:** Ya, 30 al día me parece bien, porque me imagino llamadas cortitas de unos 5 minutos. Hagamos 367 ÷ 30 en la calculadora, pero ojo con lo que sobre después de la coma, porque no puede haber media persona.  
> **Fran:** Ya, me dio 12,23... o sea 12 personas y un poquito más. Ese poquito igual son contactos que quedarían sin llamar, así que serían 13 personas, ¿no?  

### E3 · bloqueo en simplificar

| Campo | Valor |
|---|---|
| Corridas | N1_AA_r1 |
| Perfil del grupo | Primaria (P), nivel N1, estilo AA. |
| Ruta observada | P1-MRS → P2-RM → P4-WM → P5-INT → P4-WM → P2-RM → P4-WM → P2-RM → P6-VAL → P4-WM → P7-EXP → P6-VAL |
| Supuestos que emergieron | se llama a cada contacto todos los días; 20 llamadas por persona al día; 14 días de vigilancia; reparto equitativo de llamadas entre las personas |
| Modelo al que llegaron | división con redondeo |
| Dónde se trabaron y cómo se destrabaron | B12: Se resolvió entre pares (peer). Cami duda de si el dato de los 14 días sirve o es de adorno. Fran propone primero que es la duración de la vigilancia y calcula las llamadas totales; Cami nota que eso no cambia las personas por día y vuelve a preguntar. Fran relee y concluye que el dato habla de los enfermos. Proponen preguntar a la jefa cuántos días vigilar o, si no, suponer 14 y escribirlo como supuesto. |

**Qué aprende el curso.** El curso ve cómo un dato de la noticia puede confundir la simplificación. El grupo pierde tiempo dudando si los 14 días sin viajar determinan el periodo de vigilancia, y lo destraba al separar lo que dice el dato de lo que ellos deciden suponer. Comparado con E1 y E4, que también suponen el periodo pero lo dejan a confirmar con la jefa, este grupo nunca justifica las llamadas por persona con un tiempo ni con una jornada. Además, aunque pasa por la fase de validar, la corrida no registra una validación del resultado.

**Extracto de diálogo simulado.**

> **Cami:** Sí, lo hice en la calculadora: 367 : 20 = 18,35, así que hay que subir a 19. Pero ¿y lo de los 14 días? No sé si eso sirve para algo o es solo un dato de adorno.  
> **Fran:** Mmm, yo creo que los 14 días sirven para saber por cuántos días hay que llamar a cada uno, o sea que el equipo trabajaría 14 días. ¿Calculamos 367 × 14 para ver cuántas llamadas son en total, o eso no cambia cuántas personas necesitamos?  
> **Cami:** Yo creo que no cambia cuántas personas, porque cada día igual son 367 llamadas. Con la calculadora, 367 × 14 = 5138 sería el total de los 14 días. Pero no sé si esos 14 días son para llamar o solo es que los enfermos no viajaron, ¿tú qué crees?  
> **Fran:** Mmm, releyendo, dice que los enfermos pasaron 14 días sin viajar antes de enfermar, así que creo que no habla de cuánto hay que llamar. Podríamos pedirle a la jefa cuántos días hay que vigilar, y si no, suponer 14 y escribirlo como suposición.  

### E4 · reintentos y margen

| Campo | Valor |
|---|---|
| Corridas | N4_AA_r1 |
| Perfil del grupo | Primaria (P), nivel N4, estilo AA. |
| Ruta observada | P2-RM → P4-WM → P2-RM → P6-VAL → P4-WM → P6-VAL → P2-RM → P6-VAL → P7-EXP |
| Supuestos que emergieron | 5 minutos por llamada; 4 horas diarias de llamadas por persona; 20% de contactos requiere reintento (dos llamadas); 14 días de seguimiento provisional, a confirmar con la jefa; margen por nuevos contactos o ausencias |
| Modelo al que llegaron | proporcional |
| Dónde se trabaron y cómo se destrabaron | sin bloqueos |

**Qué aprende el curso.** El curso ve un grupo que vuelve varias veces a simplificar y a validar. Primero nota que su cálculo queda justo; luego agrega un supuesto de reintentos con porcentaje y vuelve a calcular; al final comprueba que la lista de cada persona cabe en sus horas y hasta cuántos contactos aguanta el plan. Comparado con E1, incorpora los reintentos como supuesto explícito en vez de usar un sobrante, y deja una regla para crecer si aparecen más contactos. Como los demás, no contrasta su tiempo por llamada con una medición.

**Extracto de diálogo simulado.**

> **Fran:** Sí, 8 × 4 = 32 horas y alcanza para 30,6, pero queda muy justo. Si alguien no contesta y hay que reintentar, faltaría tiempo, así que yo propondría 9 personas.  
> **Cami:** Mmm, probemos con números: si al 20% hay que llamarlo dos veces, son 367 × 1,2 = 440 llamadas, 440 × 5 = 2200 min, o sea 36,7 h, y 36,7 ÷ 4 = 9,2. ¿Entonces mejor 10 personas para que nadie quede sin control?  
> **Fran:** Tienes razón, el 14 es de los enfermos, así que le preguntamos a la jefa cuántos días vigilar. Con 37 contactos por persona, 37 × 1,2 × 5 = 222 min, o sea 3,7 h y cabe en las 4 horas; ¿damos a cada uno su lista fija?  


Tabla agregada de bloqueos (6 grupos simulados):

| Transición | Grupos que se trabaron | % |
|---|---|---|
| B12 | 1/6 | 17 % |

## 5. Intervenciones graduadas por bloqueo anticipado (C5, C6)

La ayuda mínima primero; diagnosticar antes de intervenir. Ninguna ayuda entrega la regla.

| Bloqueo | Z1–Z2 motivación / retroalimentación | Z3 estratégica general | Z4 estratégica de contenido | Z5 contenido (último recurso) |
|---|---|---|---|---|
| B12 | Pregunten primero: «¿Qué tiene que hacer el equipo cada día y durante cuánto tiempo? ¿Qué dudas tienen sobre el dato de los días sin viajar?». Escuchen qué entienden por ese dato antes de decir nada. Si el grupo ya duda, reconozcan que la duda es razonable: la noticia da un dato y ustedes deciden si les sirve. | Pídanles que expliquen con sus palabras, o con un dibujo del equipo de llamadas, a quién se llama, cada cuánto y quién decide cuántos días dura la vigilancia. Que separen en dos columnas «lo que dice la noticia» y «lo que decidimos nosotros». | Pregunten: «¿Este dato habla de las personas que llaman, de los contactos o de los enfermos? Si lo usan para fijar el periodo de vigilancia, ¿cambia el número de personas que se necesitan cada día o solo el total de llamadas del periodo?». Con esto pueden revisar la duda sin recibir la respuesta. Es lo que hizo el grupo de E3 cuando destrabó este bloqueo entre pares. | Pídanles que relean en el enunciado la frase sobre los pacientes y que digan qué ocurrió y en qué momento. Recuérdenles que lo que la noticia no fija, la jefa o ellos lo deciden y lo escriben como supuesto, con su razón. Si no pueden consultar a la jefa, que dejen el periodo anotado como supuesto provisional. No les digan cuántos días elegir.** |
| B23 | Pregunten: «¿Qué valores han pensado para cada llamada y para la jornada? ¿De dónde salieron?». Valoren que ya estén anotando supuestos y pidan que los escriban en una lista. | Sugieran imaginar una llamada de principio a fin y una jornada de una persona, y anotar cada cosa que ocupa tiempo. Después, que marquen cuáles son supuestos suyos y cuáles datos de la noticia. | Pregunten: «¿Todas las horas del horario se pasan llamando? ¿Qué pasa con quien no contesta?». Que decidan un valor y lo justifiquen, sin que se les dé ningún valor. | Ofrezcan los recursos a solicitud: el recurso R3 (Cómo es una llamada de control) y el recurso R4 (Condiciones de trabajo del equipo), que no son las rutas R3 y R4 de la tarea. Con eso eligen sus valores. Que escriban los valores elegidos y su razón; no les den un número de minutos ni de horas. |
| B34 | Pregunten: «¿Qué cuenta están pensando hacer y qué quieren averiguar con ella?». Escuchen si el grupo mezcla el trabajo de una persona con el trabajo de todo el equipo. | Pidan que hagan un esquema o una tabla con una persona, su jornada y sus llamadas, y al lado el total de contactos que hay que atender cada día. | Pregunten: «¿Qué cantidad necesitan conocer sobre una sola persona para saber cuánta gente hace falta? ¿Cómo la obtienen a partir del tiempo por llamada y de las horas de llamadas que supusieron?». No se da la expresión. | Digan que tienen dos datos suyos, el tiempo de cada llamada y el tiempo disponible de una persona, y que necesitan convertirlos en una sola cantidad que se pueda comparar con los contactos. Que prueben ellos cómo combinarlos y lo expliquen en voz alta; no se les dice la cuenta. |
| B45 | Pregunten: «¿Qué cuentas han hecho y qué les dio cada una?». Pidan que lean los resultados con su unidad (llamadas, personas, días), para saber si el problema está en el cálculo o en lo que significa. | Sugieran ordenar las cuentas en una tabla con sus unidades, o rehacerlas con otros números más simples para comprobar el procedimiento, y revisar con calculadora paso a paso. | Si el resultado no es un número entero, pregunten: «¿Se puede contratar media persona? ¿Qué pasa con los contactos que sobran si se quedan con el número entero de abajo?». Se parece a lo que discutieron los grupos de E2 al revisar el resultado de la calculadora. | Que prueben la tabla de personas, aumentando de una en una hasta que las llamadas del equipo cubran a todos los contactos de un día (como en la ruta R2). Pídanles que expliquen por qué se detienen ahí. No se da el número de personas. |
| B56 | Pregunten: «Si le leyeran su resultado a la jefa, ¿qué le dirían que debe hacer?». Que lo digan en una frase y diagnostiquen si el grupo tiene una cifra pero no una propuesta. | Pidan que redacten el resultado como una recomendación para la jefa, con el número de personas y cómo se reparten los contactos entre ellas. | Pregunten: «¿Cada persona llama siempre a los mismos contactos o van cambiando? ¿Cómo se asegura que nadie quede sin control? ¿Y si alguien no contesta?». Es la discusión de las listas fijas de E1, E2 y E4. Deben decidir y justificar sin que se les diga cuál es la mejor. | Pídanles que comprueben que la lista de una persona cabe en sus horas de llamadas y que dejen anotado qué hacen con quienes no contestan. Si les falta un criterio, pueden usar el recurso R4 (Condiciones de trabajo del equipo) para decidir. No se les dice cuántos contactos por persona ni cómo repartirlos. |
| B67 | Pregunten: «¿Cómo saben que el tiempo por llamada que supusieron es razonable?». Que digan si lo han comprobado de alguna manera y reconozcan lo que sí revisaron. | Sugieran buscar una forma de medir ese tiempo en lugar de suponerlo, y de comparar el resultado con lo que esperaban antes de presentar a la jefa. | Pregunten: «¿Qué pasaría con su plan si las llamadas duran distinto de lo supuesto? ¿Cómo lo comprobarían con sus propios compañeros?». Así llegan a una medición propia sin que se les diga cómo hacerla. | Ofrezcan el recurso R5 (Posibilidad de practicar): una llamada simulada entre compañeros, cronometrada. Pídanles que comparen el tiempo medido con el supuesto, y que recalculen si difiere. No se dicta qué resultado debería salir. |

## 6. Puesta en común: orquestar soluciones múltiples (C8)

### Selección y orden

1. Primero E2 (llamadas por persona sin jornada explícita). Es la solución más corta y expone un supuesto escondido: el grupo da directamente cuántas llamadas hace cada persona al día, sin decir cuántas horas llama. Se anticipa que varios grupos de la clase la reconocerán como propia, y así el docente no parte por su ruta preferida.
2. Segundo E1 (ruta esperada). Se secuencia después de E2 para conectar: ambos hablan de llamadas de unos 5 minutos y llegan a dotaciones distintas, porque E1 hace explícita la jornada. Se pide comparar, no corregir.
3. Tercero E4 (reintentos y margen). Se selecciona para mostrar un paso más: los reintentos como supuesto con porcentaje, y el margen para nuevos contactos o ausencias. Se conecta con la pregunta de qué dotación conviene proponer a la jefa y con la validación de que la lista cabe en la jornada.
4. Cuarto E3 (bloqueo en simplificar). Cierra mostrando cómo el grupo separó lo que dice la noticia de lo que ellos deciden suponer sobre el periodo de vigilancia. Sirve para monitorear si otros grupos tuvieron la misma duda y para volver sobre la diferencia entre el dato de los enfermos y el periodo de vigilancia que elige el equipo. Se advierte que este grupo no justificó las llamadas por persona con un tiempo ni con una jornada.

### Preguntas

- ¿Qué supuestos escribió cada grupo y cuáles estaban escondidos, como la jornada en E2?
- E1 y E2 hablan de llamadas de unos 5 minutos y llegan a dotaciones distintas. ¿Qué explica la diferencia?
- ¿Para qué sirve el dato de los días sin viajar? ¿Cambia el número de personas por día o solo el total de llamadas del periodo? ¿Quién decide el periodo de vigilancia?
- ¿Qué se pierde si se reparten los contactos entre los días, como si cada uno se llamara una sola vez? ¿Qué pasa con el seguimiento diario?
- ¿Cómo trató cada grupo a quienes no contestan: con un sobrante de llamadas (E1) o con un porcentaje de reintentos (E4)? ¿Qué ventaja tiene decirlo explícitamente?
- ¿Qué pasa con el resultado si el tiempo por llamada cambia? ¿Hasta dónde sirve el plan si aparecen más contactos?
- ¿Por qué se redondea hacia arriba? ¿Qué sucede con los contactos si se redondea hacia abajo?
- ¿Qué diría cada grupo a la jefa y con qué rango de personas? ¿Qué compromiso asume cada propuesta?

### Contraste con la evidencia independiente

Para contrastar, pidan a cada grupo que haga la llamada simulada entre compañeros y la cronometre (recurso R5, a solicitud), y que compare el tiempo medido con el tiempo por llamada que había supuesto. Ese dato es independiente del modelo. Luego, que verifiquen que las llamadas diarias de su plan caben en la jornada de cada persona. Si el tiempo medido difiere del supuesto, el grupo recalcula y discute cuánto cambia la dotación. Ningún grupo simulado cronometró una llamada, y es una buena pregunta para la clase. Como referencia para el docente, cualquier dotación es válida si sus supuestos están explícitos y la cuenta es coherente; el rango de la tarea va de 6 a 16 personas, y con reintentos puede subir una o dos. No se corrige con una solución única.

## 7. Evaluación del trabajo del estudiante

Pendiente en PLT02 v0.1 (rúbrica por fase del ciclo); esta versión de la guía no la incluye.

## 8. Variantes y continuidad (P3, C9)

**Uso de variantes.** Variante hacia abajo: no existe (es null), así que no hay una versión simplificada de la tarea. Si un grupo se traba, el apoyo viene de las tarjetas a solicitud y de las ayudas graduadas de la sección correspondiente, sin entregar regla, modelo ni resultado. Variante hacia arriba (tramo S1): conviene usarla con grupos que ya tienen un cálculo con supuestos explícitos, lo validaron con la llamada simulada y terminan antes. También sirve en un curso de S1 con experiencia en modelación. Los cambios son tres: comparar dos escenarios (llamadas cortas frente a llamadas largas, con reintentos para quienes no contestan), expresar el número de personas como función del tiempo por llamada y analizar qué pasa si se agregan más contactos nuevos cada día. Esto exige pasar del cálculo por ensayo a una expresión general y a un análisis de sensibilidad.

**Acostumbramiento.** Si el grupo nunca ha modelado, conviene una actividad previa breve con un problema cotidiano con datos faltantes, por ejemplo estimar cuánto tardaría un grupo de compañeros en terminar una tarea escolar repartida entre ellos. Allí se practica estimar valores, declarar supuestos y justificarlos antes de calcular. En una secuencia, esta tarea cumple función de iniciación al ciclo completo de modelación con proporcionalidad, estimación y unidades de tiempo, incluyendo una validación con medición propia. También puede dar información diagnóstica sobre cómo simplifican los estudiantes (P2-RM), pero no es esa su función principal.

**Tarea siguiente.** No definida.

## 9. Materiales

| Material | Archivo |
|---|---|
| tarea_pdf | tarea.pdf |
| recursos_tarjetas | recursos.pdf |
| notebook | escenarios.ipynb |
| icono | icono.svg |

## 10. Trazabilidad

| Paso | Registro |
|---|---|
| Noticia | https://www.dw.com/es/detectan-en-china-tres-casos-de-coronavirus-mers-incluido-uno-mortal/a-80270466?maca=spa-rss-sp-cyt-1012-rdf |
| Diseño | claude-sonnet-5-5, prompt 1.1 |
| RUB01 | 24/24 |
| Revisión humana 1 | Carlos Rojas Bruna (2026-12-22) |
| Simulación | 6 grupos, diseño diseno_otm |
| Guía | redactor: claude-sonnet-5-5, redactor_escenarios: claude-opus-5-5, version_prompt: 1.0 |
| Revisión humana 2 | Carlos Rojas Bruna (2026-12-22) |
| Commit | — |

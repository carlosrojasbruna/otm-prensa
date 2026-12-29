# Corrida N3_AA_r1

Nivel N3 · estilos A/A · rep 1 · 15 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Okey, yo lo plantearía como una decisión con costos: evacuar si costo de evacuar < P(inundación) × costo esperado de no evacuar. ¿Te parece si partimos definiendo esas variables, y vemos qué datos nos faltan, como la cota crítica del río?  
**2. Fran:** Dale, definamos C_e = costo de evacuar, P = probabilidad de que el río pase la cota crítica y C_n = pérdidas si no evacuamos, o sea evacuar si C_e < P·C_n. Pero no tenemos P ni la cota, así que pidamos el pronóstico de crecida y el mapa de zonas inundables.  
**3. Cami:** Sí, y C_n tendría que incluir el valor de las vidas, que es lo difícil: podríamos separar C_n = daños materiales + (personas expuestas × valor por vida). Además pidamos la tasa de subida del río por día, para estimar P con el tiempo que queda.  
**4. Fran:** Ok, entonces C_n = D + N·v, con N las personas expuestas, que sería una fracción de las 7.536 según el mapa de zonas inundables. Y si N es chica, evacuamos solo esa zona, así que habría que comparar C_e por zona contra P·(D_zona + N_zona·v).  
**5. Cami:** Bien, y para la opción de esperar habría que sumar el costo de equivocarse tarde: si esperamos 24 horas, P se actualiza pero baja el tiempo disponible para evacuar. ¿Fijamos un umbral, tipo "si el río sube más de x cm por día o pasa la cota, evacuamos todo"?  
**6. Fran:** Dale, pero el umbral lo ataría al tiempo que toma evacuar: si evacuar toda la ciudad demora T horas, hay que decidir cuando (cota − 10,55)/tasa < T. Por ejemplo, si faltan 50 cm y sube 10 cm por día, quedan 5 días y esperar se justifica, pero hay que pedir T y la cota.  
**7. Cami:** Ojo que ahí asumes tasa constante, y con lluvia intensa puede acelerar; yo agregaría un margen: evacuar si (cota − 10,55)/tasa < T + M, usando la tasa máxima pronosticada. ¿Y si además dejamos evacuación escalonada, primero las zonas más bajas, para que T no dependa de toda la ciudad?  
**8. Fran:** Me parece bien el margen M y el escalonado, así T pasa a ser T_z por zona y cada zona tiene su propia regla: (cota_z − 10,55)/tasa_max < T_z + M. Una duda: ¿el valor por vida v lo dejamos como parámetro y vemos desde qué v conviene evacuar, o le ponemos un número?  
**9. Cami:** Yo lo dejaría como parámetro: despejamos v > (C_e/P − D)/N y vemos desde qué valor conviene evacuar, así no ponemos un número arbitrario. Además, la desconfianza si la crecida no llega habría que sumarla a C_e, ¿no?  
**10. Fran:** Sí, pero ojo que esa desconfianza solo aparece si la crecida no llega, así que sería C_e = C_fijo + (1−P)·C_conf, y entonces P también entra en el lado izquierdo. Con eso la condición queda C_fijo + (1−P)·C_conf < P·(D + N·v), y de ahí despejamos v otra vez.  
**11. Cami:** Tienes razón, la desconfianza depende de P. Despejando queda v > [C_fijo + (1−P)·C_conf − P·D] / (P·N). ¿Armamos ya la lista de datos que pedimos (cota, tasa máxima, mapa por zonas, T_z) y la regla de decisión para entregar?  
**12. Fran:** Dale, pedimos cota crítica por zona, tasa máxima pronosticada, N_z del mapa, T_z, C_fijo, C_conf y D. Regla: evacuar la zona z si (cota_z − 10,55)/tasa_max < T_z + M y v supera ese umbral; si no, esperar y reevaluar.  
**13. Cami:** Falta pedir P, o sea el pronóstico de probabilidad de que el río pase la cota, porque el umbral de v depende de eso. Agregándolo, entregamos: pedimos cota_z, tasa_max, N_z, T_z, C_fijo, C_conf, D y P, y aplicamos tu regla por zona, ¿ok?  
**14. Fran:** ENTREGAMOS: pedimos cota_z, tasa_max, N_z, T_z, C_fijo, C_conf, D y P. Por zona, evacuamos si v > [C_fijo + (1−P)·C_conf − P·D]/(P·N_z), y lo hacemos en cuanto (cota_z − 10,55)/tasa_max < T_z + M; si no, esperamos y reevaluamos.  
**15. Cami:** DE ACUERDO  

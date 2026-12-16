# Corrida N4_AA_r1

Nivel N4 · estilos A/A · rep 1 · 12 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Parece un problema de muestreo para estimar una proporción: tomamos una muestra aleatoria de la lista y vemos qué fracción realmente salió libre. Pero primero habría que preguntar qué población es la lista, ¿los 1.500 que dicen haber sido liberados?  
**2. Fran:** Sí, la población sería los 1.500 nombres, y el parámetro es p, la proporción que de verdad salió libre. Para el tamaño usaría n = z²·p(1−p)/e² con p = 0,5 como peor caso, y como N es finita, corregiría con n/(1 + (n−1)/N).  
**3. Cami:** Con z = 1,96 y e = 0,05 me da n₀ ≈ 384, y corregido 384/(1 + 383/1500) ≈ 306 nombres. Pero ojo, si no todos responden, el problema es el sesgo por no respuesta: ¿cómo escogemos a los que sí podemos ubicar sin sesgar la muestra?  
**4. Fran:** Sorteamos con números aleatorios sobre la lista numerada, sin elegir a dedo a los fáciles de ubicar, e insistimos en los que no responden. Después acotamos: p entre L/n y (L + no ubicados)/n, como peor y mejor caso.  
**5. Cami:** Me gustan las cotas. Para el criterio, calculemos el intervalo al 95% de p y comparemos: si 1.500·L/n queda muy por debajo de 1.500, la cifra no es creíble, pero ¿qué umbral ponemos, 90%?  
**6. Fran:** Yo fijaría el umbral antes de ver los datos, digamos 95%, y diría que la cifra no es creíble si el límite superior de p̂ ± 1,96·√(p̂(1−p̂)/n) queda bajo 0,95. Pero ojo, hay que definir "libertad": plena o con medidas cautelares cambia mucho p̂.  
**7. Cami:** Buen punto lo de "libertad", y también habría que preguntar si la lista incluye los 9.000 archivados o solo los 1.500. Además, con p̂ cerca de 1 la fórmula normal falla, así que usaría Clopper-Pearson o la cota de "regla del tres", 3/n.  
**8. Fran:** Tienes razón, con p̂ cerca de 1 mejor Clopper-Pearson; con n = 306 la regla del tres da 3/306 ≈ 1%, así que alcanza para distinguir 95% de 100%. Además cruzaría la lista con los 319 de Foro Penal: cualquier nombre que aparezca ahí sería un "liberado" que sigue detenido.  
**9. Cami:** La regla del tres solo vale si salen 0 fallas en los 306; si aparece alguna, vamos con Clopper-Pearson. Y el cruce con Foro Penal ayuda, pero solo detecta lo que ellos registran, así que no reemplaza la muestra.  
**10. Fran:** Cierto, el cruce con Foro Penal es solo un control extra, no reemplaza la muestra. Propongo cerrar así: n ≈ 306 por sorteo aleatorio, umbral de 95% fijado antes, Clopper-Pearson, cotas por no respuesta y cruce con los 319. ¿Lo redactamos?  
**11. Cami:** ENTREGAMOS: n ≈ 306 por sorteo aleatorio sobre la lista numerada de 1.500, con "libertad" definida antes (plena vs. cautelar) y umbral de 95% fijado antes. Se estima con Clopper-Pearson, se acota por no respuesta y se cruza con los 319 de Foro Penal; pediríamos además la lista de los 9.000 archivados.  
**12. Fran:** DE ACUERDO  

# Corrida N3_AA_r1

Nivel N3 · estilos A/A · rep 1 · 12 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Okey, es un problema de muestreo, ¿no? Yo diría que primero hay que definir qué es la población: ¿los 1.500 liberados, o los 9.000 casos archivados? Porque no es lo mismo y cambia el tamaño de la muestra.  
**2. Fran:** Sí, es muestreo. Yo partiría por los 1.500, porque es la cifra que se puede comprobar persona por persona: ¿está libre o no? Y los 9.000 archivados serían una segunda población, con otra muestra aparte.  
**3. Cami:** Dale, partamos por los 1.500. Para el tamaño usaría la fórmula de proporciones, n = z²·p(1−p)/e², con p = 0,5, 95% de confianza y e = 5%, que da unos 385, y después corregimos por población finita.  
**4. Fran:** Ya, 385 y con la corrección por población finita queda n = 385/(1 + 384/1500) ≈ 306. Pero ojo, ¿qué proporción estaríamos estimando? Si el criterio es "está libre sí o no", habría que fijar un umbral, por ejemplo qué porcentaje de verificados nos haría dudar de la cifra.  
**5. Cami:** Buen punto, Fran. Yo diría que probamos H₀: p ≥ 0,95 contra p < 0,95, y si en la muestra de 306 sale bastante menos de eso, dudamos. Pero ojo, también habría que pedir cómo definen "liberado", porque no es lo mismo libertad plena que medidas cautelares.  
**6. Fran:** Para escogerlos numeraría la lista del 1 al 1.500 y sortearía 306 números con la calculadora, sin repetir. Ojo con los que no responden: si los botamos sesgamos, así que yo los contaría como "no verificados", no como libres.  
**7. Cami:** Bien, así p̂ = libres verificados / 306 queda como cota inferior, y le armaría el intervalo p̂ ± 1,96·√(p̂(1−p̂)/306). Además pediría cruzar la lista con los 319 de Foro Penal, porque si alguno aparece en los 1.500 como liberado, ya hay una contradicción directa.  
**8. Fran:** Ojo, con los no verificados como "no libres", un p̂ bajo no prueba que mientan. Diría que es creíble si el límite inferior del intervalo supera 0,90, dudosa si el superior queda bajo 0,95, y si no, no concluyente.  
**9. Cami:** Me parece bien el criterio, pero con los que no responden reportaría dos extremos: p̂ mínimo (todos no libres) y p̂ máximo (todos libres). Y quedaría la muestra de los 9.000 archivados, ¿la hacemos igual con n = 385/(1 + 384/9000)?  
**10. Fran:** Sí, sería n = 385/(1 + 384/9000) ≈ 369, casi igual al 385 de antes. Pero ojo, "archivado" se verifica con el expediente en el tribunal y no con la persona, así que habría que pedir que la lista traiga el número de causa.  
**11. Cami:** ENTREGAMOS: muestra aleatoria simple de 306 de los 1.500 y de 369 de los 9.000 (por número de causa). Reportamos p̂ mínimo y máximo por los que no responden, y la cifra es creíble si el límite inferior del IC supera 0,90. Además cruzamos con los 319 de Foro Penal.  
**12. Fran:** Casi de acuerdo, pero falta el otro lado del criterio: dudosa si el límite superior del IC queda bajo 0,95, y si queda en medio, no concluyente. Si lo agregamos, ahí sí, DE ACUERDO.  

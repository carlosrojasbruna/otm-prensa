# Corrida N3_AA_r1

Nivel N3 · estilos A/A · rep 1 · 9 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Mmm, o sea que nos faltan datos, ¿no? Yo pensaba: toneladas de CO2 = pasajeros × emisión por pasajero, entonces primero tendríamos que estimar cuánto CO2 emite un pasajero en un vuelo Madrid-Barcelona o así.  
**2. Fran:** Sí, yo también lo plantearía así: T = 531.397 × e, donde e son las toneladas de CO2 por pasajero. Pero e depende de la distancia de cada ruta, ¿o usamos un valor promedio y listo?  
**3. Cami:** Yo usaría un promedio, pero que dependa de la distancia: e = d × k, con d la distancia media (Madrid-Barcelona unos 500 km) y k los kg de CO2 por pasajero y km. Si k es como 0,15, saldría e = 500 × 0,15 = 75 kg, ¿te parece?  
**4. Fran:** Me parece bien. Entonces T = 531.397 × 75 kg = 39.854.775 kg, o sea unas 39.855 toneladas. Pero Valencia, Sevilla y Málaga no son 500 km, así que quizás el promedio de distancia sea menor, ¿no?  
**5. Cami:** Sí, tienes razón: Valencia como 300, Sevilla 390 y Málaga 430, así que el promedio sería unos 400 km. Entonces e = 400 × 0,15 = 60 kg y T = 531.397 × 60 = 31.883.820 kg, unas 31.900 toneladas.  
**6. Fran:** Ojo que ese promedio de 400 km supone que cada ruta aportó igual de pasajeros, y Barcelona seguro aportó más, así que quizás e sea algo mayor que 60 kg. Y la estimación depende sobre todo de k, porque si k fuera 0,1 o 0,2 el resultado cambia mucho, ¿pedimos ese dato?  
**7. Cami:** Sí, pidamos k y cuántos pasajeros fueron por ruta. Con k = 0,1 saldría 531.397 × 40 = 21.255.880 kg y con 0,2, 42.511.760 kg, o sea entre unas 21.000 y 42.000 toneladas.  
**8. Fran:** ENTREGAMOS: T = 531.397 × d × k, con d ≈ 400 km y k entre 0,1 y 0,2 kg/pasajero·km, da entre 21.000 y 42.000 toneladas, y la mejor estimación es unas 32.000. Depende de k y de los pasajeros por ruta.  
**9. Cami:** DE ACUERDO, pero agreguemos que los valores de k y las distancias son supuestos nuestros y no datos, y que d × k ya incluye que el avión no va lleno. Si nos dan la información de verdad, recalculamos.  

# Corrida N1_AA_r1

Nivel N1 · estilos A/A · rep 1 · 13 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Ay, esto no trae todos los datos... ¿Cuánto CO2 emite un avión por pasajero? Eso no lo sabemos, ¿o sí? Yo creo que habría que multiplicar los 531.397 pasajeros por algo.  
**2. Fran:** Sí, yo tampoco me sé ese dato... pero si es pasajeros por "kilos de CO2 por pasajero", nos daría kilos y después hay que pasarlo a toneladas, ¿no? ¿Podemos pedir ese dato, o lo estimamos nosotras?  
**3. Cami:** Sí, pidámoslo, pero también falta saber cuántos kilómetros hay de Madrid a esas ciudades, porque no es lo mismo ir a Barcelona que a Málaga. ¿Y si lo planteamos como: pasajeros × km × kg de CO2 por pasajero por km?  
**4. Fran:** Ah, tiene sentido, así sale kg de CO2 por pasajero-kilómetro y los km se cancelan con los de la distancia. Pero ojo, los 531.397 son el total de las cuatro ciudades, así que habría que saber cuántos pasajeros fueron a cada una, o usar un promedio de km, ¿no?  
**5. Cami:** Sí, mejor usamos un promedio de km, porque no sabemos cuántos fueron a cada ciudad. Madrid–Barcelona serán unos 500 km, ¿no?, y Málaga y Sevilla un poco menos, así que pongamos 450 km de promedio.  
**6. Fran:** Pero Valencia queda bastante más cerca, como 300 km, ¿no?, así que 450 de promedio me parece mucho; quizás 400. Con eso sería 531.397 × 400 × (kg CO2 por pasajero-km), y ese último dato lo tendríamos que pedir.  
**7. Cami:** Ya, 400 km de promedio entonces. Anoto: CO2 (kg) = 531.397 × 400 × k, y después ÷ 1000 para pasarlo a toneladas, donde k es el dato que pedimos. ¿Y la seguridad dependería de si el promedio de km y ese k son buenos, no?  
**8. Fran:** Sí, depende de esos dos, y como k lo pedimos, ahí está la mayor duda. Por ejemplo, si k fuera 0,1, quedaría 531.397 × 400 × 0,1 ÷ 1000 ≈ 21.256 toneladas, pero si k cambia, todo cambia, ¿no?  
**9. Cami:** Me dio lo mismo con la calculadora: 531.397 × 400 = 212.558.800, × 0,1 y ÷ 1000 da 21.255,88. ¿Y si en vez de un solo número entregamos la fórmula, para que ellos pongan el k que sea?  
**10. Fran:** Sí, la fórmula sirve, pero la tarea pide un número, ¿no? Entreguemos la fórmula y un ejemplo con k = 0,1 (unas 21.000 toneladas), diciendo que si k va de 0,08 a 0,15 cambia bastante.  
**11. Cami:** Dale, calculé con la calculadora: con k = 0,08 da unas 17.000 toneladas y con k = 0,15 unas 31.900, o sea que va de 17.000 a 32.000 más o menos. ¿Lo escribimos así, con la fórmula y ese rango, y también anotamos que falta confirmar el k y los 400 km?  
**12. Fran:** Sí, dale, así queda claro de qué depende. ENTREGAMOS: CO2 (t) = 531.397 × 400 × k ÷ 1000; con k entre 0,08 y 0,15 son unas 17.000 a 32.000 toneladas, y depende de confirmar k y los 400 km.  
**13. Cami:** DE ACUERDO. Revisé las cuentas con la calculadora y me dan igual: 17.005 y 31.884 toneladas.  

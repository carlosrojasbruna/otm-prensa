# Corrida N3_AA_r1

Nivel N3 · estilos A/A · rep 1 · 14 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Lo primero sería aclarar qué significa "precisión de 30 %": si de cada 100 veces que el perro marca, 30 llevan droga de verdad, entonces el 70 % son falsos positivos. ¿Tú lo entiendes así o como que detecta solo el 30 % de la droga que hay?  
**2. Fran:** Yo lo entiendo como tú, que de las veces que el perro marca, solo el 30 % tiene droga, pero no está claro, es ambiguo. Si fuera la otra, la sensibilidad, igual tendríamos que saber cuánta gente lleva droga para sacar cuántos revisados no llevaban nada.  
**3. Cami:** Ok, entonces asumamos que 30 % es de las veces que marca. Si 11 personas fueron acusadas por posesión, y eso serían los aciertos, 11/0,30 ≈ 37 marcadas en total, o sea unas 26 revisadas sin nada, ¿te cuadra?  
**4. Fran:** Me cuadra el cálculo: 11/0,30 ≈ 36,7, o sea unas 37 marcadas y 37 − 11 = 26 sin nada. Pero ojo, asumimos que todas las acusadas eran aciertos del perro, y no sabemos cuántas de las 37 revisiones terminaron en acusación, ¿pedimos ese dato?  
**5. Cami:** Buen punto, Fran: sí, pidamos cuántas veces marcaron los perros en total y cuántas de esas terminaron en hallazgo. Mientras tanto, 26 de 20.000 es solo 0,13 %, pero ¿qué hacemos con los 127 análisis de pastillas, nos sirven para algo?  
**6. Fran:** Yo creo que las 127 muestras sirven para comparar: el análisis de pastillas encontró 127 casos con droga, y los perros solo 11 acusados entre 20.000. Pero ojo, no sabemos cuántas de esas 127 tenían sustancias peligrosas, habría que pedir ese dato.  
**7. Cami:** Ahí no sé, Fran: 127 es cuántas muestras examinaron, no cuántas tenían droga, y además la gente las lleva voluntariamente. Entonces no es comparable con los 11 de los perros, ¿pedimos cuántas salieron con sustancias peligrosas?  
**8. Fran:** Tienes razón, me equivoqué: 127 son muestras examinadas, no casos con droga, y además es voluntario, así que no se compara directo con los 11. Sí pidamos cuántas salieron peligrosas, y también cuánta gente llevaba droga en total, porque sin eso no sabemos cuántos consumidores los perros no detectaron.  
**9. Cami:** Exacto, sin ese dato no sabemos la sensibilidad, y 30 % de precisión con 26 revisados sin nada no es tan terrible. Entonces, ¿armamos la recomendación o falta algo más, por ejemplo qué pasa con la gente revisada, como si la registran a la fuerza?  
**10. Fran:** Sí, falta eso, y además 26 es solo una estimación basada en que los 11 fueron todos aciertos del perro. Propongo una recomendación condicional: mantenerlos solo si nos dan los datos de sensibilidad y de cómo tratan a los revisados, ¿te parece?  
**11. Cami:** Me parece, pero ojo: 26 son el 0,13 % de los asistentes, aunque de las 37 marcadas son el 70 % (26/37). Pongamos las dos cifras en la recomendación, ¿te parece? Yo la redacto: "Mantenerlos solo si entregan datos de sensibilidad, de cuántas marcas terminan en hallazgo y de cómo tratan a los revisados".  
**12. Fran:** Me parece, pero agreguemos que 26 y 37 son estimaciones, porque suponen que los 11 acusados fueron todos aciertos del perro. Con las dos cifras (0,13 % de los asistentes y 70 % de las marcadas) y esa aclaración, yo diría que ya podemos entregar.  
**13. Cami:** ENTREGAMOS: Estimamos unas 37 marcadas y 26 sin nada (0,13 % de los asistentes, 70 % de las marcadas), suponiendo que los 11 fueron aciertos. Recomendamos mantenerlos solo si entregan datos de sensibilidad, de hallazgos por marca y del trato a los revisados.  
**14. Fran:** DE ACUERDO  

# Corrida N4_AA_r1

Nivel N4 · estilos A/A · rep 1 · 10 turnos · término: acuerdo · modelo claude-sonnet-5-5

**1. Cami:** Primero hay que definir qué es "precisión 30 %". Yo diría que de cada 100 alertas, 30 tenían droga; si las 11 acusaciones son los aciertos, 11/0,3 ≈ 37 alertas, o sea unos 26 revisados sin nada. ¿Les parece?  
**2. Fran:** Sí, precisión = VP/(VP+FP) = 0,3, entonces alertas ≈ 11/0,3 ≈ 37 y FP ≈ 26. Pero asumimos que las 11 acusaciones son todas aciertos; habría que pedir el número real de alertas.  
**3. Cami:** Sí, y además 11 acusados no son lo mismo que 11 con droga encima, así que 26 es una estimación. Pidamos alertas totales, cuántas búsquedas encontraron algo, y cuánta gente llevaba droga, porque con 20.000 asistentes la prevalencia importa para la sensibilidad.  
**4. Fran:** Exacto, sin la prevalencia no podemos calcular la sensibilidad: con 11 de 20.000 sería 0,055 %, pero seguro hay más gente con droga que no detectaron. También las 127 muestras del análisis de pastillas sirven de comparación, pidamos cuántas tenían sustancias peligrosas.  
**5. Cami:** Ojo, esos 0,055 % son 11/20.000, no la sensibilidad; esa es VP/(VP+FN) y necesitamos cuánta gente llevaba droga. Probemos con un «qué pasa si»: con 5 % serían 1.000 personas y detectaron 11, o sea ≈1,1 %.  
**6. Fran:** Tienes razón, esos 0,055 % eran 11/20.000, no la sensibilidad. Con 1 % serían 200 personas y 11/200 = 5,5 %, y aun con 10 % (2.000) daría 0,55 %, así que la sensibilidad es bajísima en cualquier caso, ¿lo anotamos como argumento?  
**7. Cami:** Sí, anotémoslo, pero como condicional: si las 11 acusaciones son todos los aciertos, la sensibilidad queda entre 0,55 % y 5,5 %. ¿Armamos la recomendación con eso, más el 70 % de alertas falsas y el análisis de pastillas?  
**8. Fran:** Dale: con 26 de 37 alertas falsas (≈70 %) y sensibilidad entre 0,55 % y 5,5 %, recomendaría no depender de los perros y reforzar el análisis de pastillas. Condicionado a confirmar los datos reales de alertas, ¿lo escribimos así?  
**9. Cami:** ENTREGAMOS: Si las 11 acusaciones son todos los aciertos, hay ≈37 alertas y ≈26 revisados sin nada (70 %), y la sensibilidad queda entre 0,55 % y 5,5 %. Recomendamos no depender de los perros y reforzar el análisis de pastillas, pidiendo antes los datos reales.  
**10. Fran:** DE ACUERDO. Solo agregaría que el 5 % de prevalencia era un supuesto nuestro, no un dato, pero ya quedó como condicional en lo que entregamos.  

# Guion de Shoel Arteaga

## Diapositiva 7, aproximadamente un minuto

Tomamos como estado la posición del punto medio del eje de las ruedas y su orientación: x, y y theta. Son tres coordenadas, pero tenemos dos entradas, la velocidad longitudinal v y la velocidad angular omega. El robot no recibe una orden de velocidad lateral independiente.

Con movimiento sobre un plano y sin deslizamiento lateral, las ecuaciones son x punto igual a v por coseno de theta, y punto igual a v por seno de theta y theta punto igual a omega. Por eso usamos el modelo del uniciclo. Al ordenar velocidades nulas, las tres derivadas se anulan en cualquier pose. Esa es la familia de equilibrios que analizamos.

## Diapositiva 8, aproximadamente un minuto

Derivamos las ecuaciones respecto del estado y de la entrada para obtener A y B. En reposo, v es cero y toda la matriz A se anula. La matriz de controlabilidad queda formada por B y cuatro columnas nulas, y su rango es dos.

Esto significa que el linealizado en reposo pierde la dirección lateral. No significa que el TurtleBot3 sea incapaz de cambiar lateralmente de posición: puede hacerlo combinando giros y desplazamientos. El script confirma las derivadas simbólicas, las compara con diferencias numéricas y reproduce el rango para tres orientaciones. Estas son comprobaciones matemáticas; la validación física corresponde a los ensayos de la sección 3.

## Preguntas para preparar la defensa

- ¿Por qué no se usa velocidad de rueda como entrada? Porque este análisis trabaja con velocidades del cuerpo. La sección 3 relaciona ambas representaciones mediante r y L.
- ¿Puede haber un equilibrio con v distinta de cero? No para una pose constante: la suma de los cuadrados de las velocidades de traslación vale v al cuadrado.
- ¿Por qué A es cero en reposo? Las únicas derivadas no nulas posibles contienen v, y en el equilibrio v es cero.
- ¿Rango dos significa que el robot no se puede estacionar? No. Esa conclusión se refiere al modelo linealizado en reposo y no recoge las maniobras del sistema no lineal.
- ¿Ya se verificó el robot real? No. El código de esta sección verifica las ecuaciones; el grupo debe aportar mediciones para la validación física.

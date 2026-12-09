# Espacio de estados

<div align="justify">

El análisis de la sección 4 dispone del [desarrollo ampliado](../docs/secciones/seccion_4_estados.md) y de la [síntesis en Word](../docs/secciones/seccion_4_estados.docx).

</div>



<div align="justify">

`verificar_modelo.py` obtiene los jacobianos, comprueba los equilibrios con entrada nula, calcula el rango de controlabilidad del linealizado y contrasta las derivadas numéricamente. Se ejecuta desde la raíz:

</div>



```bash
python -m state_space.verificar_modelo
```

<div align="justify">

Genera `results/verificacion_modelo.json` y `results/tabla_3_equilibrios.csv`. Los resultados corresponden a verificaciones matemáticas del modelo.

</div>

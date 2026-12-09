# Espacio de estados

Responsable actual de la sección 4: Carina Lora. El código y los resultados existentes se conservan como base de revisión, junto con el [desarrollo ampliado](../docs/secciones/seccion_4_estados.md) y el [Word breve](../docs/secciones/seccion_4_estados.docx).

`verificar_modelo.py` obtiene los jacobianos, comprueba los equilibrios con entrada nula, calcula el rango de controlabilidad del linealizado y contrasta las derivadas numéricamente. Se ejecuta desde la raíz:

```bash
python -m state_space.verificar_modelo
```

Genera `results/verificacion_modelo.json` y `results/tabla_3_equilibrios.csv`. Son verificaciones matemáticas. Carina deberá revisar su interpretación y registrar sus aportes propios antes de integrarlos al informe.

El historial conserva la elaboración previa del material; el nuevo reparto no implica una revisión ya realizada por Carina.

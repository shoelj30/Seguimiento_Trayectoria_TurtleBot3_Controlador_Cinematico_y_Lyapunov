# Cinemática y validación

<div align="justify">

Carpeta para la sección 3: modelo del uniciclo, restricción no holónoma, mapeo de velocidades de rueda y casos de validación de la Tabla 2.
Responsable: Alexis Pulupa.

</div>



## Archivos incluidos
<div align="justify">

- `validacion_cinematica.py`: implementa el modelo del uniciclo, verifica la restricción no holónoma y el mapeo $(v, \omega) \leftrightarrow (\omega_R, \omega_L)$, y genera `results/tabla_2_validacion.csv` y `results/validacion_cinematica.json`.
- `registro_prueba_tb3.py`: nodo ROS 2 (`rclpy`) para ejecutar el ensayo en el TurtleBot3 Burger y registrar `/odom` y `/joint_states` en formato CSV.

</div>



## Ejecución
<div align="justify">

Desde la raíz del repositorio:

</div>



```bash
python3 kinematics/validacion_cinematica.py
```

## Estado actual
<div align="justify">

- **Casos analíticos (reposo, línea recta y giro de 90°):** validados numéricamente con parámetros medidos físicamente en el TurtleBot3 Burger ($r = 0.033\text{ m}$ a partir de $D = 6.6\text{ cm}$, y $L = 0.160\text{ m}$).
- **Contraste preliminar en hardware real:** ensayo en línea recta mediante MATLAB/ROS 1 (69 muestras, $v_{\text{cmd}} = 0.15\text{ m/s}$ durante $4\text{ s}$) con una diferencia longitudinal de $3.5\text{ mm}$ entre el modelo y la odometría del robot.
</div>

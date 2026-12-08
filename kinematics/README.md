# Cinemática y validación

Carpeta para la sección 3: modelo del uniciclo, restricción no holónoma, mapeo de velocidades de rueda y casos de validación de la Tabla 2.
Responsable: Alexis Pulupa.

## Archivos incluidos
- `validacion_cinematica.py`: implementa el modelo del uniciclo, verifica la restricción no holónoma y el mapeo $(v, \omega) \leftrightarrow (\omega_R, \omega_L)$, y genera `results/tabla_2_validacion.csv` y `results/validacion_cinematica.json`.
- `registro_prueba_tb3.py`: nodo ROS 2 (`rclpy`) para ejecutar el ensayo en el TurtleBot3 Burger y registrar `/odom` y `/joint_states` en formato CSV.

## Ejecución
Desde la raíz del repositorio:

```bash
python3 kinematics/validacion_cinematica.py
```

## Estado actual
- **Casos analíticos (reposo, línea recta y giro de 90°):** validados con parámetros nominales temporales ($r = 0.033\text{ m}$, $L = 0.160\text{ m}$).
- **Caso experimental (TurtleBot3 Burger):** pendiente de actualización tras la medición física de $r$, $L$ y el ensayo en laboratorio.

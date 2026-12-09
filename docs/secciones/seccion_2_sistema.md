# 2. Descripción del sistema y parámetros

<div align="justify">

Responsable: Lizbeth Quinga. Estado: apartado preparado para completar. Extensión orientativa: una página.

</div>



## Descripción del robot

<div align="justify">

[Describir el TurtleBot3 Burger efectivamente disponible: actuadores, encoders, IMU, tarjeta de control, computadora y sensores. Contrastar el inventario físico con el manual de ROBOTIS, referencia [3]. Registrar las versiones comprobadas en el laboratorio.]

</div>



<div align="justify">

El planteamiento compartido propone ROS 2 Jazzy y Ubuntu 24.04. Estos datos deben confirmarse en el equipo utilizado. El informe identificará las herramientas realmente empleadas, incluidos los scripts actuales en Python y cualquier desarrollo posterior en MATLAB.

</div>



## 2.1 Sistemas de referencia

<div align="justify">

[Definir el marco del entorno, el marco del cuerpo en el punto medio del eje motriz y el marco del sensor elegido. Indicar ejes, origen y sentido positivo de giro. Incluir la transformación homogénea entre el entorno y el cuerpo, y la transformación del sensor respecto del cuerpo que solicita la plantilla.]

</div>



<div align="justify">

[Explicar la correspondencia con los marcos observados en tf2. Incorporar una captura o registro verificable del robot; no asumir que el árbol coincide con un ejemplo. La referencia [4] describe el significado de odom y base_link y advierte sobre la deriva de odometría.]

</div>



**Figura 1.** [Insertar el esquema rotulado del robot con marcos, radio de rueda y separación entre ruedas. Añadir el pie y citar la figura en el texto.]

**Tabla 1. Parámetros del sistema.**

| Símbolo | Descripción | Valor | Unidad | Fuente |
| --- | --- | --- | --- | --- |
| r | Radio efectivo de rueda | [Medir] | m | [Instrumento, procedimiento y fecha] |
| L | Separación entre centros de ruedas | [Medir] | m | [Instrumento, procedimiento y fecha] |
| m | Masa del robot utilizado | [Medir o documentar] | kg | [Medición o ficha técnica y configuración] |
| I_z | Momento de inercia respecto del eje vertical | [Estimar o documentar] | kg·m² | [Geometría, hipótesis y cálculo, o fuente] |
| v_max | Límite de velocidad lineal utilizado | [Justificar] | m/s | [Fuente y límite adoptado] |
| omega_max | Límite de velocidad angular utilizado | [Justificar] | rad/s | [Fuente y límite adoptado] |

<div align="justify">

Los valores nominales de los scripts de Alexis son temporales; no constituyen mediciones del grupo. El respaldo de las mediciones se organizará en [config/](../../config/README.md). Toda estimación o supuesto debe identificarse como tal.

</div>

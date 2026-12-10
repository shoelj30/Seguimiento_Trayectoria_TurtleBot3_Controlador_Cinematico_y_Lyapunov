# 1. Problema y contexto de aplicación

<div align="justify">

**1.1 Problema.** En las plantas de manufactura, la inspección periódica de maquinaria requiere recorridos repetitivos alrededor de los equipos para supervisar sus condiciones de funcionamiento. Se propone automatizar estos desplazamientos mediante el TurtleBot3 Burger, considerando un área experimental de 3 × 3 m y una velocidad lineal de operación limitada a 0.15 m/s, inferior a la velocidad máxima de 0.22 m/s especificada por el fabricante [3]. Como objetivo de desempeño se establece un error RMS de posición no superior a 0.05 m. La configuración diferencial del robot presenta una restricción no holónoma que impide su desplazamiento lateral instantáneo [1], lo que plantea un desafío para el diseño de controladores de seguimiento.

</div>



<div align="justify">

**1.2 Contexto de aplicación.** La aplicación se orienta a los recorridos de inspección asociados al mantenimiento preventivo de maquinaria industrial. Se propone una trayectoria circular para representar la inspección perimetral de un equipo y una trayectoria lemniscata para representar recorridos alternados entre dos equipos. En este tipo de aplicaciones, la movilidad, la localización y la planificación del movimiento constituyen elementos fundamentales [2]. La automatización de estos desplazamientos favorecería la precisión y repetibilidad de los recorridos de inspección.

</div>



<div align="justify">

**1.3 Alcance.** El avance de la semana 8 comprende la caracterización del TurtleBot3 Burger [3], la deducción y validación del modelo cinemático, la representación en espacio de estados, la determinación de sus equilibrios y su linealización. Para la semana 16 se desarrollará el modelo dinámico simplificado y se implementarán los controladores cinemáticos y de Lyapunov mediante ROS 2, comparando experimentalmente el error RMS, el error máximo, el tiempo de asentamiento y el esfuerzo de control. Se excluyen la generación de mapas, la evasión de obstáculos y la instrumentación destinada al diagnóstico de maquinaria.

</div>



<div align="justify">

Las referencias [1]–[3] se encuentran en [la bibliografía compartida](../referencias.md).

</div>

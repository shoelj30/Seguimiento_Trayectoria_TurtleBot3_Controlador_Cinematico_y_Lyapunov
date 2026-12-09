# 1. Problema y contexto de aplicación

<div align="justify">

**1.1 Problema.** El problema consiste en mantener el desplazamiento de un robot diferencial próximo a una trayectoria de referencia en un entorno interior. La pose debe evolucionar mediante avances y giros, pues la rodadura ideal impide el movimiento lateral instantáneo [1]. Se empleará el TurtleBot3 Burger para estudiar cómo esta restricción y las diferencias entre geometría nominal y real condicionan el seguimiento.

</div>



<div align="justify">

**1.2 Contexto de aplicación.** Se propone como aplicación el recorrido de una plataforma de inspección por pasillos de una bodega de manufactura ligera. El interés es disponer de un desplazamiento repetible entre puntos de observación. La movilidad, la localización y la planificación son componentes relacionados de este tipo de sistema [2]; este proyecto aborda el modelado y el seguimiento, mientras que la instrumentación de inspección queda fuera del alcance. El escenario es una propuesta de aplicación que se evaluará mediante ensayos de laboratorio.

</div>



<div align="justify">

**1.3 Alcance.** El avance de la semana 8 comprende la descripción y parametrización del TurtleBot3 Burger [3], la deducción y validación del modelo cinemático, sus equilibrios y la linealización en espacio de estados. Para la entrega final se prevén trayectorias circular y lemniscata, un modelo dinámico simplificado y la comparación de controladores cinemático y de Lyapunov mediante errores de seguimiento. Se excluyen SLAM, evasión dinámica de obstáculos e integración de sensores de inspección. Las dimensiones de la pista y los límites de operación se establecerán con mediciones y fuentes verificables.

</div>



<div align="justify">

Las referencias [1]–[3] se encuentran en [la bibliografía compartida](../referencias.md).

</div>

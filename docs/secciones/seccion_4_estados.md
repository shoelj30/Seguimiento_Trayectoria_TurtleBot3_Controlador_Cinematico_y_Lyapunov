# 4. Espacio de estados, equilibrios y linealización

## 4.1 Estado, entradas y supuestos

<div align="justify">

Se toma como estado la pose planar del punto medio del eje de las ruedas, $q=(x,y,\theta)^T$, con $x,y$ en metros y $\theta$ en radianes. Las entradas son $u=(v,\omega)^T$, donde $v$ es la velocidad longitudinal en m/s y $\omega$ la velocidad angular en rad/s. El modelo tiene orden $n=3$ y dos entradas independientes, $m=2$. No existe una entrada lateral directa, por lo que el modelo cinemático está subactuado en las coordenadas de pose.

</div>



<div align="justify">

Se supone movimiento sobre un plano, rodadura sin deslizamiento lateral y seguimiento ideal de las velocidades ordenadas. El marco del cuerpo tiene su eje longitudinal en el sentido de avance y $\theta$ se mide en sentido antihorario desde el eje global $x$. Este es el modelo cinemático del uniciclo utilizado para robots diferenciales [1]. La dinámica de los actuadores y la fricción quedan fuera de este análisis.

</div>



## 4.2 Modelo, equilibrios y jacobianos

<div align="justify">

El modelo en espacio de estados es

</div>



$$
\dot q=f(q,u)=\begin{bmatrix}v\cos\theta\\v\sin\theta\\\omega\end{bmatrix}.
$$

<div align="justify">

La restricción no holónoma resulta de proyectar la velocidad sobre el eje lateral:

</div>



$$-\sin\theta\,\dot x+\cos\theta\,\dot y=0.$$

<div align="justify">

Para una pose constante, $f(q^*,u^*)=0$ exige $v^*\cos\theta^*=v^*\sin\theta^*=0$ y $\omega^*=0$. Al sumar los cuadrados de las dos primeras ecuaciones se obtiene $(v^*)^2=0$. Por tanto, el conjunto completo de equilibrios es

</div>



$$\mathcal E=\{(q^*,u^*):q^*\in\mathbb R^2\times S^1,\ u^*=(0,0)^T\}.$$

<div align="justify">

Toda pose es equilibrio con entrada nula. El sistema no tiene deriva porque $f(q,0)=0$. Una velocidad longitudinal distinta de cero describe movimiento y no puede figurar como equilibrio de esta pose.

</div>



<div align="justify">

Los jacobianos generales son

</div>



$$A(q,u)=\frac{\partial f}{\partial q}=\begin{bmatrix}0&0&-v\sin\theta\\0&0&v\cos\theta\\0&0&0\end{bmatrix},\qquad B(q,u)=\frac{\partial f}{\partial u}=\begin{bmatrix}\cos\theta&0\\\sin\theta&0\\0&1\end{bmatrix}.$$

<div align="justify">

Con $\delta q=q-q^*$ y $\delta u=u-u^*$, el modelo de primer orden alrededor de un equilibrio es $\delta\dot q=A^*\delta q+B^*\delta u$. En todos los equilibrios $A^*=0_{3\times3}$ y $B^*=B(\theta^*)$.

</div>



Tabla 3. Equilibrios representativos y su linealización. Las poses se eligen para comprobar el cálculo; no son mediciones.

| Pose $q^*$ | Entrada $u^*$ | $A^*$ | $B^*$, por filas | Rango de $\mathcal C$ |
| --- | --- | --- | --- | --- |
| $(0,0,0)^T$ | $(0,0)^T$ | $0_{3\times3}$ | $(1,0);(0,0);(0,1)$ | 2 |
| $(0,0,\pi/2)^T$ | $(0,0)^T$ | $0_{3\times3}$ | $(0,0);(1,0);(0,1)$ | 2 |
| $(0,0,\pi)^T$ | $(0,0)^T$ | $0_{3\times3}$ | $(-1,0);(0,0);(0,1)$ | 2 |

## 4.3 Interpretación y verificación

<div align="justify">

Como $A^*=0$, la matriz de controlabilidad es $\mathcal C=[B^*\ A^*B^*\ (A^*)^2B^*]=[B^*\ 0\ 0]$. Sus dos columnas independientes producen $\operatorname{rango}\mathcal C=2<3$. El linealizado en reposo permite desplazamiento longitudinal y cambio de orientación, pero pierde la dirección lateral $(-\sin\theta^*,\cos\theta^*,0)^T$. Su validez es local: las variaciones angulares pequeñas justifican la aproximación de primer orden.

</div>



<div align="justify">

Este resultado no establece incontrolabilidad del sistema no lineal. En el modelo ideal, combinaciones de avance y giro producen desplazamientos que el linealizado en reposo no representa [1]. Como comprobación complementaria, con $g_1=(\cos\theta,\sin\theta,0)^T$ y $g_2=(0,0,1)^T$, la convención $[g_1,g_2]=Dg_2g_1-Dg_1g_2$ da $(\sin\theta,-\cos\theta,0)^T$. El determinante de $[g_1\ g_2\ [g_1,g_2]]$ es 1. Bajo entradas con ambos signos y sin obstáculos locales, este modelo satisface la condición de controlabilidad local no lineal. Este complemento no determina por sí solo el controlador que debe elegirse.

</div>



<div align="justify">

El programa `state_space/verificar_modelo.py` obtiene $A$ y $B$ con SymPy, verifica el rango simbólico y numérico, y contrasta las derivadas mediante diferencias centrales. Los archivos de `results/` contienen esas comprobaciones. No evalúan el error físico de seguimiento del TurtleBot3.

</div>



## Referencia utilizada

<div align="justify">

[1] K. M. Lynch y F. C. Park, *Modern Robotics: Mechanics, Planning, and Control*. Cambridge University Press, 2017, secs. 13.3.1–13.3.2. Material complementario de los autores: https://modernrobotics.northwestern.edu/nu-gm-book-resource/13-3-1-modeling-of-nonholonomic-wheeled-mobile-robots/ y https://modernrobotics.northwestern.edu/nu-gm-book-resource/13-3-2-controllability-of-wheeled-mobile-robots-part-4-of-4/.

</div>

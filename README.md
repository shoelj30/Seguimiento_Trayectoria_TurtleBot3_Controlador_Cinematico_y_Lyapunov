# Seguimiento De Trayectoria Del TurtleBot3

<p align="justify">
Proyecto de Robótica IEAD842, Escuela Politécnica Nacional, Tema 1: Seguimiento de trayectoria del TurtleBot3 con controlador cinemático y de Lyapunov. Modalidad A: hardware del laboratorio.
</p>

## Equipo

| Integrante | Apartados del avance | Ubicación |
| --- | --- | --- |
| Shoel Arteaga | Sección 1 y Anexo A | [Problema y contexto](docs/secciones/seccion_1_problema.md), [declaración de IA](docs/anexos/anexo_A_IA.md) |
| Lizbeth Quinga | Secciones 2 y 5 | [Sistema y parámetros](docs/secciones/seccion_2_sistema.md), [plan de trabajo](docs/secciones/seccion_5_plan.md) |
| Alexis Pulupa | Sección 3 | [Cinemática y validación](kinematics/README.md) |
| Carina Lora | Sección 4 y Anexo B | [Espacio de estados](docs/secciones/seccion_4_estados.md), [autoevaluación](docs/anexos/anexo_B_revision.md) |
| Todos | Anexo C | [Guion de la exposición](docs/anexos/anexo_C_exposicion.md) |

<p align="justify">
La asignación indica quién coordina cada apartado. Las contribuciones realizadas se acreditan con sus archivos y commits.
</p>

## Documentación

| Ubicación | Contenido y estado |
| --- | --- |
| [Índice del avance](docs/README.md) | Orden de integración, responsables y pendientes |
| [Secciones](docs/secciones/README.md) | Preparación de apartados para cada integrante del equipo |
| [Referencias](docs/referencias.md) | Bibliografía compartida en formato IEEE y fuentes consultadas |
| [Evidencias](evidencias/README.md) | Fotografías y capturas de mediciones, configuración y ensayos |
| [Parámetros](config/README.md) | Mediciones, fuentes y marcos |
| [Cinemática](kinematics/README.md) | Desarrollo de la cinemática del robot |
| [Espacio de estados](state_space/README.md) | Definición del estado y las entradas, equilibrios y linealización |

## Reproducción

<p align="justify">
Entorno previamente comprobado para los cálculos existentes: Python 3.14.4. Desde la raíz del repositorio:
</p>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m state_space.verificar_modelo
python kinematics/validacion_cinematica.py
```

<p align="justify">
El primer script genera <code>results/verificacion_modelo.json</code> y <code>results/tabla_3_equilibrios.csv</code>. El segundo genera <code>results/validacion_cinematica.json</code> y <code>results/tabla_2_validacion.csv</code>. Estos comandos regeneran sus resultados.
</p>

<p align="justify">
El registro con el robot se describe en <a href="kinematics/README.md">kinematics/README.md</a> y requiere el entorno ROS 2 del laboratorio; sus dependencias no forman parte de <code>requirements.txt</code>.
</p>

<p align="justify">
El nuevo planteamiento del equipo propone ROS 2 Jazzy sobre Ubuntu 24.04 y MATLAB para el análisis. Los archivos de cálculo disponibles actualmente están en Python. El informe debe identificar el lenguaje y las versiones realmente utilizados; una versión MATLAB queda pendiente si el equipo mantiene esa elección.
</p>

## Verificación automática

<p align="justify">
El <a href=".github/workflows/verificacion.yml">workflow</a> ejecuta las comprobaciones de <code>state_space/verificar_modelo.py</code> cuando cambian ese modelo, las dependencias o el workflow, y permite iniciarlas desde <strong>Actions → Verificar modelo → Run workflow</strong>. No ejecuta el ensayo físico ni el registro ROS 2.
</p>

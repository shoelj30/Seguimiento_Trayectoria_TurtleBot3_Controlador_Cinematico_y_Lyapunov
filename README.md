# Seguimiento De Trayectoria Del TurtleBot3 

Proyecto de Robótica IEAD842, Escuela Politécnica Nacional, Tema 1: Seguimiento de trayectoria del TurtleBot3 con controlador cinemático y de Lyapunov. Modalidad A: hardware del laboratorio.


## Equipo

| Integrante | Apartados del avance | Ubicación |
| --- | --- | --- |
| Shoel Arteaga | Sección 1 y Anexo A | [Problema y contexto](docs/secciones/seccion_1_problema.md), [declaración de IA](docs/anexos/anexo_A_IA.md) |
| Lizbeth Quinga | Secciones 2 y 5 | [Sistema y parámetros](docs/secciones/seccion_2_sistema.md), [plan de trabajo](docs/secciones/seccion_5_plan.md) |
| Alexis Pulupa | Sección 3 | [Cinemática y validación](kinematics/README.md) |
| Carina Lora | Sección 4 y Anexo B | [Espacio de estados](docs/secciones/seccion_4_estados.md), [autoevaluación](docs/anexos/anexo_B_revision.md) |
| Todos | Anexo C | [Guion de la exposición](docs/anexos/anexo_C_exposicion.md) |

La asignación indica quién coordina cada apartado. Las contribuciones realizadas se acreditan con sus archivos y commits. 

## Documentación

| Ubicación | Contenido y estado |
| --- | --- |
| [Índice del avance](docs/README.md) | Orden de integración, responsables y pendientes |
| [Secciones](docs/secciones/README.md) | Preparación de apartados para cada integrante del equipo |
| [Referencias](docs/referencias.md) | Bibliografía compartida en formato IEEE y fuentes consultadas |
| [Parámetros](config/README.md) | Mediciones, fuentes y marcos |
| [Cinemática](kinematics/README.md) | Desarrollo de la cinemática del robot|
| [Espacio de estados](state_space/README.md) | Cálculos realidos, estado y entrada realizados, análisis de equilibrio|



## Reproducción

Entorno previamente comprobado para los cálculos existentes: Python 3.14.4. Desde la raíz del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m state_space.verificar_modelo
python kinematics/validacion_cinematica.py
```

El primer script genera `results/verificacion_modelo.json` y `results/tabla_3_equilibrios.csv`. El segundo genera `results/validacion_cinematica.json` y `results/tabla_2_validacion.csv`. Estos comandos regeneran sus resultados.

El registro con el robot se describe en [kinematics/README.md](kinematics/README.md) y requiere el entorno ROS 2 del laboratorio; sus dependencias no forman parte de `requirements.txt`.

El nuevo planteamiento del equipo propone ROS 2 Jazzy sobre Ubuntu 24.04 y MATLAB para el análisis. Los archivos de cálculo disponibles actualmente están en Python. El informe debe identificar el lenguaje y las versiones realmente utilizados; una versión MATLAB queda pendiente si el equipo mantiene esa elección.

## Verificación automática

El [workflow existente](.github/workflows/verificacion.yml). Ejecuta las comprobaciones de `state_space/verificar_modelo.py` cuando cambian ese modelo, las dependencias o el workflow, y permite iniciarlas desde **Actions → Verificar modelo → Run workflow**. No ejecuta el ensayo físico ni el registro ROS 2.


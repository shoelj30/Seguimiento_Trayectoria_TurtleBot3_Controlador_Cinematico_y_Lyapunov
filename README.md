# Seguimiento de trayectoria del TurtleBot3

Proyecto de Robótica IEAD842, Escuela Politécnica Nacional, periodo 2026-B. Tema 1: seguimiento de trayectoria del TurtleBot3 con controlador cinemático y de Lyapunov. Modalidad A: hardware del laboratorio.

El avance de la semana 8 comprende la descripción y parametrización del robot, el modelo cinemático validado, el análisis en espacio de estados y el plan hasta la entrega final. Las trayectorias, la dinámica y los controladores corresponden a las semanas 9 a 16.

## Equipo

| Integrante | Apartados del avance | Ubicación |
| --- | --- | --- |
| Shoel Arteaga | Sección 1 y Anexo A | [Problema y contexto](docs/secciones/seccion_1_problema.md), [declaración de IA](docs/anexos/anexo_A_IA.md) |
| Lizbeth Quinga | Secciones 2 y 5 | [Sistema y parámetros](docs/secciones/seccion_2_sistema.md), [plan de trabajo](docs/secciones/seccion_5_plan.md) |
| Alexis Pulupa | Sección 3 | [Cinemática y validación](kinematics/README.md) |
| Carina Lora | Sección 4 y Anexo B | [Espacio de estados](docs/secciones/seccion_4_estados.md), [autoevaluación](docs/anexos/anexo_B_revision.md) |
| Todos | Anexo C | [Guion de la exposición](docs/anexos/anexo_C_exposicion.md) |

La asignación indica quién coordina cada apartado. Las contribuciones realizadas se acreditan con sus archivos y commits; la revisión de un material previo no cambia su autoría histórica.

## Documentación

| Ubicación | Contenido y estado |
| --- | --- |
| [Índice del avance](docs/README.md) | Orden de integración, responsables y pendientes |
| [Aporte de Shoel](docs/entrega/Aporte_Shoel_Arteaga.docx) | Sección 1, referencias citadas y Anexo A; pendiente de revisión y firmas |
| [Secciones](docs/secciones/README.md) | Texto de Shoel y apartados preparados para Lizbeth y Carina |
| [Referencias](docs/referencias.md) | Bibliografía compartida en formato IEEE y fuentes consultadas |
| [Parámetros](config/README.md) | Mediciones, fuentes y marcos a cargo de Lizbeth |
| [Cinemática](kinematics/README.md) | Aporte de Alexis conservado íntegramente |
| [Espacio de estados](state_space/README.md) | Cálculos existentes como base de revisión para Carina |
| `results/` | Tablas 2 y 3 y resultados de las comprobaciones existentes |

Los tres casos actuales de la Tabla 2 son numéricos y utilizan parámetros nominales temporales. Las mediciones físicas de r y L y el caso experimental siguen pendientes, como indica la documentación de Alexis. La Tabla 3 contiene comprobaciones matemáticas de equilibrios y jacobianos.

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

El [workflow existente](.github/workflows/verificacion.yml) se conserva. Ejecuta las comprobaciones de `state_space/verificar_modelo.py` cuando cambian ese modelo, las dependencias o el workflow, y permite iniciarlas desde **Actions → Verificar modelo → Run workflow**. No ejecuta el ensayo físico ni el registro ROS 2. La comprobación de cinemática conserva su ejecución local.

## Integración

El informe grupal tendrá un máximo de cinco páginas de contenido, con referencias y anexos aparte. El Word de Shoel es un aporte parcial para incorporar al documento grupal. El PDF final se preparará cuando estén completos los apartados y se conozcan el número de grupo y la fecha de entrega.

Cada integrante completará el Anexo C según las diapositivas que elabore. El guion vigente está en ese anexo. Los archivos previos de `slides/` se conservan como material histórico y no se han modificado.

Los aportes se registran desde la cuenta de cada integrante mediante GitHub Desktop. Se mantienen mensajes de commit de una o dos palabras, como «Organizar avance» o «Medir parámetros», y se sincronizan con **Push origin**. El acceso del docente y las invitaciones del equipo se gestionan en GitHub.

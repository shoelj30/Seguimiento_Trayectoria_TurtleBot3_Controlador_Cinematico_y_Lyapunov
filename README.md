# Seguimiento de trayectoria del TurtleBot3 con controlador cinemático y de Lyapunov

Proyecto de Robótica IEAD842, periodo 2026-B, Escuela Politécnica Nacional. Tema 1, modalidad A: hardware del laboratorio.

El avance de la semana 8 cubre la descripción del robot, los parámetros, la cinemática validada y el análisis en espacio de estados. Las trayectorias circular y lemniscata, la dinámica y la comparación de controladores corresponden a la entrega final.

## Ejecutar la sección 4

Se necesita Python 3.14 para reproducir el entorno comprobado en esta computadora. Desde la carpeta del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m state_space.verificar_modelo
```

El programa deduce los jacobianos con SymPy, prueba tres poses de equilibrio y contrasta las derivadas con diferencias centrales. Guarda los resultados en `results/verificacion_modelo.json` y `results/tabla_3_equilibrios.csv`. Un error en las comprobaciones termina la ejecución con un código distinto de cero.

Los casos son verificaciones matemáticas. No constituyen mediciones del robot ni sustituyen la validación cinemática de la Tabla 2. El modelo usa velocidades del cuerpo como entradas, por lo que esta sección no necesita valores de radio ni separación de ruedas. La sección 3 sí requiere esos parámetros.

## Archivos y responsables

| Ruta | Contenido | Responsable según el reparto del equipo |
| --- | --- | --- |
| `docs/seccion_4_espacio_estados.md` | Desarrollo matemático y explicación | Shoel Arteaga |
| `docs/Seccion_4_Shoel_Arteaga.docx` | Sección editable para integrar en el informe | Shoel Arteaga |
| `state_space/` | Verificación simbólica y numérica | Shoel Arteaga |
| `config/tb3_params.json` | Parámetros, fuentes y marcos verificados | Liz |
| `kinematics/` | Modelo cinemático y validación de la sección 3 | Cuarto integrante, nombre pendiente |
| `data/` | Datos y descripción de los ensayos del laboratorio | Liz y responsable de cinemática |
| `docs/` | Secciones 1 y 5, referencias e integración del informe | Cari |
| `slides/` | Guion, enlace y coordinación de diapositivas | Shoel Arteaga, con aportes de todos |

La sección de Shoel está desarrollada. Las carpetas de los otros integrantes contienen instrucciones de integración y datos pendientes, no contribuciones atribuidas a ellos.

## Trabajo con GitHub Desktop

1. Abrir este repositorio en GitHub Desktop y seleccionar **Fetch origin** antes de comenzar.
2. Crear una rama para la actividad, por ejemplo `shoel/espacio-estados`, `liz/parametros` o `cari/contexto-plan`.
3. Revisar los cambios y hacer commits que describan aportes reales. Cada integrante debe usar su propia identidad de Git.
4. Publicar la rama y abrir una solicitud de cambios hacia `main`. Revisar la verificación automática antes de integrarla.

El repositorio se prepara con visibilidad privada. Para que el docente pueda revisarlo, añadir su cuenta y las de los compañeros en **Settings → Collaborators**. Los usuarios están pendientes. La existencia de un commit inicial con asistencia de IA no acredita por sí sola dominio del contenido ni trabajo de los demás integrantes.

## Datos pendientes

Faltan el número de grupo, el nombre completo del cuarto integrante, los correos institucionales, el escenario industrial acordado, los parámetros medidos, los registros experimentales y la distribución/versiones de ROS 2 del laboratorio. No reemplazar esos datos con los números de ejemplo de la conversación.

## Integridad y alcance

Consultar `docs/uso_IA.md` para la declaración de la asistencia utilizada. Cada integrante debe verificar y poder explicar su parte antes de firmar la declaración institucional. El informe conserva el límite de cinco páginas, sin referencias ni anexos. La presentación tiene un máximo de diez diapositivas y ocho minutos.

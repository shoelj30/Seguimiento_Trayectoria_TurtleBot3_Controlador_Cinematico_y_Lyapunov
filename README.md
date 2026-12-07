# Repositorio del proyecto de Robótica

Tema 1: seguimiento de trayectoria del TurtleBot3 con controlador cinemático y de Lyapunov. Modalidad A, hardware del laboratorio. Robótica IEAD842, EPN, periodo 2026-B.

Este repositorio es compartido por el equipo. La encomienda de Shoel Arteaga comprende la sección 4 del informe, su script de verificación, la organización del repositorio con un README reproducible y la integración de las diapositivas. Su exposición corresponde a las láminas 7 y 8, aproximadamente dos minutos. Su aporte está disponible; los integrantes añadirán sus propias secciones cuando estén listas.

## Equipo

| Integrante | Responsabilidad |
| --- | --- |
| Carina Lora | Contexto, planificación e integración del informe |
| Lizbeth Quinga | Descripción del robot, parámetros y sistemas de referencia |
| Alexis Pulupa | Modelo cinemático y validación |
| Shoel Arteaga | Espacio de estados, repositorio y presentación |

Las cuatro carpetas acordadas están preparadas: `docs/` para el informe y la documentación; `config/` para los parámetros del robot; `kinematics/` para el modelo cinemático y su validación; y `state_space/` para el análisis de Shoel Arteaga. Los README de `config/` y `kinematics/` conservan esas carpetas en Git y describen los aportes pendientes.

La estructura está preparada para colaborar, pero los accesos se conceden en GitHub. Los compañeros necesitan invitaciones aceptadas con acceso de escritura. El docente debe poder consultar el repositorio. En un repositorio privado de cuenta personal, GitHub solo admite colaboradores con escritura; para asignarle un rol de lectura individual se necesita un repositorio de organización. Fuente: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository.

## Entregables

| Archivo | Para qué sirve |
| --- | --- |
| [Sección 4 en Word](docs/Seccion_4_Shoel_Arteaga.docx) | Texto de una página para integrar en el informe grupal: estado y entradas, equilibrios, jacobianos, Tabla 3 e interpretación |
| [Script de verificación](state_space/verificar_modelo.py) | Evidencia reproducible de los cálculos simbólicos y numéricos |
| [Tabla de equilibrios](results/tabla_3_equilibrios.csv) | Tres casos matemáticos con el rango de controlabilidad |
| [Resultados completos](results/verificacion_modelo.json) | Salida del script, matrices y errores de la comprobación numérica |
| [Desarrollo explicado](docs/seccion_4_espacio_estados.md) | Derivación ampliada para estudiar y preparar la defensa |
| [Presentación](slides/README.md) y [guion de Shoel Arteaga](slides/guion_shoel.md) | Ubicación de las diapositivas y explicación para exponer las láminas 7 y 8 |
| [Registro de IA](docs/uso_IA.md) | Información para completar la declaración que exige la consigna |

La presentación grupal sigue siendo un borrador: la parte de Shoel Arteaga está desarrollada y la integración final depende de recibir los aportes del resto. La entrega para el informe es el Word; los demás archivos permiten reproducir y defender sus cálculos.

## Verificación

Entorno comprobado: Python 3.14.4. Desde la carpeta del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m state_space.verificar_modelo
```

Si el entorno ya está instalado, basta con activarlo y ejecutar el último comando. El programa calcula los jacobianos con SymPy, verifica tres equilibrios y contrasta las derivadas con diferencias centrales. Actualiza los dos archivos de `results/` y termina con error si una comprobación falla.

Estas pruebas verifican las ecuaciones. La validación física del robot y la Tabla 2 corresponden a la sección 3. Como las entradas elegidas son v y ω, la sección 4 no requiere esperar las mediciones de r y L.

## Verificación automática

El [workflow](.github/workflows/verificacion.yml) ejecuta el mismo script en una máquina de GitHub. Prepara Python, instala las dependencias y comprueba los jacobianos, los equilibrios y la controlabilidad. Si una comprobación falla, la ejecución muestra un error.

Se activa al subir cambios del modelo, las dependencias o el propio workflow a `main`, y en solicitudes de cambios hacia esa rama. También puede iniciarse desde **Actions → Verificar modelo → Run workflow**. Al terminar correctamente, el resumen incluye **Artifacts → resultados-modelo**, con el JSON y el CSV generados, disponibles durante siete días.

Los cálculos están programados en `state_space/verificar_modelo.py`; el workflow automatiza su ejecución. Es una ayuda opcional para comprobar que el código sigue funcionando después de los cambios del equipo. El mismo análisis puede ejecutarse en la computadora con los comandos anteriores. Los resultados automáticos no acreditan ensayos con el robot real.

Documentación: [GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) y [ejecución manual](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).

## Configuración

`requirements.txt` fija las dependencias. `.gitignore` evita subir el entorno virtual y archivos temporales. `.gitattributes` conserva formatos de texto consistentes.

La carpeta `.venv` es el entorno local de Python: aparece en el explorador, pero Git la ignora y no forma parte de la entrega. `state_space/__init__.py` permite ejecutar el script como módulo.

Para incorporar cambios, revisar los archivos en GitHub Desktop, hacer un commit con una descripción concreta y usar **Push origin**. Cada integrante debe aportar desde su propia identidad de Git y poder explicar lo que entrega. Usar mensajes de commit de una o dos palabras, como «Modelo inicial» o «Equipo completo».

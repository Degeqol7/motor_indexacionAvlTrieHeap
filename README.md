[README.md](https://github.com/user-attachments/files/36359370/README.md)
# Motor de Indexación y Búsqueda Eficiente
Proyecto Integrador de Algoritmos y Estructuras de Datos II.
Sistema de gestión y búsqueda para 1,000,000 de registros utilizando estructuras de datos propias implementadas desde cero (Árbol AVL, Árbol Trie y Min-Heap), sin el uso de diccionarios ni librerías nativas de Python.

## 👥 Integrantes
- Sulca Flores, Maria Fernanda
- Quispe Chauca, Palmira Keyla
- Gutierrez Quispe, Diego Joel
- Berrocal Quintana, Yuliana

## 🛠️ Requisitos previos
- Python 3.10 o superior
- Flask (para la interfaz web)

## 📂 Estructura del Proyecto
- `app.py`: Servidor web Flask (Interfaz de usuario con formularios).
- `gestor.py`: Clase GestorDatos que integra y sincroniza las tres estructuras.
- `modelos.py`: Clase Registro con validaciones de tipos.
- `generar_datos.py`: Script generador de los archivos CSV (escenarios y dataset principal).
- `estructuras/`: Carpeta con las implementaciones propias del AVL, Trie y Heap.
- `experimento/`: Scripts para las pruebas de rendimiento y benchmarks (E01-E05).
- `templates/`: Archivos HTML de la interfaz web.

## 🚀 Instalación de Flask (Guía de solución de problemas)
Si al intentar ejecutar `app.py` te sale el error **`ModuleNotFoundError: No module named 'flask'`**, debes instalar Flask. Dependiendo de tu entorno (especialmente si usas Spyder), `pip` a veces no se reconoce directamente. Sigue estos pasos:
Opción 1: Instalación normal (CMD o Terminal)
pip install flask
Opción 2: Si usas Spyder y pip falla
Si la consola de Spyder te dice que "pip no se reconoce", usa este comando dentro de la consola de IPython para instalar Flask en el entorno correcto de Spyder:
import sys
import subprocess
subprocess.check_call([sys.executable, "-m", "ensurepip", "--upgrade"])
subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
Opción 3: Si te da error de permisos
Abre la consola de Windows (CMD) como administrador y ejecuta el instalador de Python apuntando a la ruta del entorno de Spyder:
"C:\ProgramData\spyder-6\envs\spyder-runtime\python.exe" -m pip install flask
Verificar la instalación:
Ejecuta en tu consola:
import flask
print(flask.__version__)
Si te muestra un número de versión (ej. 3.1.3), ¡ya está instalado!

## 🗂️ Generación de Datos (PASO PREVIO OBLIGATORIO)
Antes de ejecutar la interfaz web o los experimentos, es necesario generar el archivo de datos principal. El proyecto espera encontrar un archivo llamado exactamente `personas_1000000.csv` en la carpeta raíz.
Para generarlo, ejecuta el script generador con los parámetros de cantidad y nombre:
python generar_datos.py 1000000 personas_1000000.csv
Si solo deseas generar los escenarios más pequeños para las pruebas (1k, 10k, 100k, 500k), ejecuta el script sin argumentos:
python generar_datos.py
NOTA IMPORTANTE: Si generas el archivo con otro nombre, debes actualizar la línea donde se abre el CSV en `app.py` y en `experimento/experimento.py` para que coincida con el nombre que elegiste.

## 💻 Instrucciones de Ejecución
1. Ejecutar la Interfaz Web (Flask)
Abre tu terminal o consola de Spyder y ejecuta:
python app.py
Luego, abre tu navegador web e ingresa a: http://127.0.0.1:5000
(Nota: Asegúrate de que el archivo personas_1000000.csv esté ubicado en la carpeta raíz del proyecto).
2. Ejecutar las pruebas de rendimiento (Consola)
Abre el archivo experimento/experimento.py en tu IDE (Spyder) y ejecuta los métodos para probar el CRUD y las métricas de rendimiento (RF10).
3. Ejecutar pruebas comparativas (Línea Base)
Para ver la comparación de rendimiento contra los métodos convencionales (búsqueda secuencial y ordenamiento), ejecuta el script:
python comparaciones.py

Nota: Este proyecto fue desarrollado como parte del curso de Algoritmos y Estructuras de Datos II de la Universidad Nacional José María Arguedas.

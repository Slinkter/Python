# Diagnóstico Técnico — `sesion0/` y `sesion1/` (`Version01`)

> **Alcance:** Inspección en solo lectura de `sesion0/` y `sesion1/` ejecutada contra el entorno `ds-312` (Python 3.12.16, pandas 3.1.1, openpyxl 3.1.5, nbformat 5.11.1, matplotlib 3.11.2).  
> **Nota:** `progreso.py` solo registra `sesion1`..`sesion6`, por lo que el diagnóstico de `sesion0/` se integra en este informe.

---

## 1. Resumen de Inventario

### 1.1 `sesion0/`

| Archivo | Tipo | Tamaño (bytes) | SHA-256 | Estado / Uso en `Version01` |
|---|---|---:|---|---|
| `sesion0/.DS_Store` | Metadato macOS | 6,148 | `359776bde62408a8cc9ee4bc199f2f1671e04e68fd5febaaa9b418f1072008db` | Basura de Finder; sin uso. |
| `sesion0/mortalidad_materna_02-14.zip` | ZIP | 1,455,974 | `1923fea54313d12593e054cfca5906cec0d13160ad842da49345ef14298ad4ba` | Contiene 1 entrada idéntica al CSV en disco; sin referencias en ningún notebook. |
| `sesion0/mortalidad_materna_2002-2014.csv` | Dataset CSV | 9,993,818 | `3c547ad7a5c3e75a2572e84b56cac04e9ecac23033ae8f65ab7c4cf4c7d4a9e6` | Falla UTF-8 (`0xf1`); abre con `encoding="latin-1"` (`15330 x 58`). Huérfano (0 referencias). |
| `sesion0/mortalidad_materna_2002-2014.xlsx` | Dataset Excel | 4,901,761 | `09f41c4f69e73a5718bdb267a0a6d2538dd2f9f72d773049fc01087e5ac98f40` | Hoja `mortalidad_materna_2002-2014.cs` (`15330 x 58`), abre en `ds-312` con `UserWarning`. Huérfano (0 referencias). |

**Comparación exacta `mortalidad_materna_02-14.zip` vs archivos en `sesion0/`:**
- Contenido del ZIP (`zipfile.ZipFile.infolist()`): únicamente `mortalidad_materna_2002-2014.csv` (`file_size=9993818`, `compress_size=1455812`, `crc=0xf16862b9`, `sha256=3c547ad7a5c3e75a2572e84b56cac04e9ecac23033ae8f65ab7c4cf4c7d4a9e6`).
- Coincidencia **100% idéntica byte a byte** con `sesion0/mortalidad_materna_2002-2014.csv` (`size=9993818`, `crc32=0xf16862b9`, `sha256=3c547ad7a5c3e75a2572e84b56cac04e9ecac23033ae8f65ab7c4cf4c7d4a9e6`).
- `sesion0/mortalidad_materna_2002-2014.xlsx` (`crc32=0xd0941b2c`) tiene las mismas dimensiones `(15330, 58)`, mismos nombres de columnas y mismos conteos de nulos (`Descripción de la ocupación habitual`: 87; `Año de la certificación`: 2697; `Día de la certificación`: 2697), pero `df_csv.equals(df_x)` da `False` porque 31 filas de `'Descripción de la escolaridad'` difieren únicamente en espacios laterales (`str.strip()` produce igualdad exacta).
- Búsqueda en todo `Version01` (`.ipynb`, `.py`, `.md`, `.txt`, `.sh`): **ningún** notebook ni script referencia `mortalidad_materna`, `2002-2014` ni `sesion0/` (solo `PROMPT_MODERNIZACION.md` menciona `sesion0`).

### 1.2 `sesion1/`

#### Notebooks y checkpoints
| Archivo | Formato / Validación | Kernelspec / `language_info.version` | Celdas (código / md / con output) | Tamaño (bytes) | SHA-256 |
|---|---|---|---:|---:|---|
| `sesion1/Untitled.ipynb` | nbformat 4.0 / OK | `ds` (`python3`) / `3.14.1` | 18 (18 / 0 / 6) | 115,330 | `5d61fed617dece8996b397ccc9a50aabd5ac344004d8336b86c2bf57a75d35a1` |
| `sesion1/intro/1. Sesión-1.ipynb` | nbformat 4.0 / OK | `Python 3` (`python3`) / `3.4.1` | 103 (64 / 39 / 0) | 25,744 | `0095225a76012751f0d71c1417d546e25db379f36350628320cf41e3a1d27577` |
| `sesion1/intro/1. Sesión-2.ipynb` | nbformat 4.0 / OK | `Python 3` (`python3`) / `3.5.1` | 18 (12 / 6 / 4) | 8,186 | `8d0efa8c3e8d2ba46e055b90dec918cd9bcbc474d8157681291102c69692e20a` |
| `sesion1/intro/1. Sesión-3.ipynb` | nbformat 4.0 / OK | `Python 3` (`python3`) / `3.4.1` | 130 (76 / 54 / 64) | 58,861 | `4b09cc800d55555c712315cad50f6814ab53ed6fb8a57a6e3880d6693a63f35d` |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | nbformat 4.0 / OK | `ds` (`python3`) / `3.14.1` | 71 (71 / 0 / 7) | 13,810 | `6704f5c71b5da8b9174024cd3aeb6e7caa5fc4c9af044b66c498a791e0188e61` |
| `sesion1/intro/.ipynb_checkpoints/1. Sesión-1-checkpoint.ipynb` | Checkpoint Jupyter | — | — | 21,731 | `8d33c15c70cffe2966a79f1a7b4257443c39fdf622bcb31259cf2fb7873db8d9` |
| `sesion1/intro/.ipynb_checkpoints/1. Sesión-3-checkpoint.ipynb` | Checkpoint Jupyter | — | — | 58,334 | `c900ccc95e2417e75f2ed2143bc2b070d4b9f03d13305b4379e11007225f55a8` |

#### Datasets y paquetes Python en `sesion1/`
| Archivo | Tipo / Dimensiones | Tamaño (bytes) | SHA-256 | Uso / Compatibilidad `ds-312` |
|---|---|---:|---|---|
| `sesion1/Encuesta.xlsx` | Excel, hoja `Form Responses 1` (`43 x 8`) | 12,229 | `c6caa3498fc055a5b416a5c275676bb18b145e502de69f4aab0efe6fd05a1f58` | Usado por `sesion1/Untitled.ipynb`; abre en `ds-312` con `pd.read_excel(..., names=...)`. |
| `sesion1/intro/mipaquete/__init__.py` | Paquete Python (vacío) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Usado por `1. Sesión-3.ipynb` (celda 113) y `1. Sesión-4-workspace.ipynb` (celdas 58-59). |
| `sesion1/intro/mipaquete/saludos.py` | Módulo Python (`def hola()`) | 37 | `7df1379f0299b7ff9ab89176f3085a859986e444f0cfb1263fb27f040fd0ec23` | Sintaxis compatible Python 3.12 (`print("Hola alumnos")`). |
| `sesion1/intro/nssample/part1/frutas/manzanas.py` | Namespace package (`PEP 420`) | 33 | `4ac83e6472de0b81b9cf6745c7998f9676eac91cb9574ea12419822ece435058` | Usado por `1. Sesión-3.ipynb` (115-121) y `1. Sesión-4-workspace.ipynb` (63-66). Compatible 3.12. |
| `sesion1/intro/nssample/part2/frutas/naranjas.py` | Namespace package (`PEP 420`) | 34 | `cd985f6ed495aab9f0241548f47a3823046b352ac434344ee67c913f94308fba` | Usado por `1. Sesión-3.ipynb` (120-121) y `1. Sesión-4-workspace.ipynb` (63, 67). Compatible 3.12. |
| `sesion1/intro/nssample/part3/frutas/uvas.py` | Namespace package (`PEP 420`) | 30 | `95b0b5f048f97000e42c14204ddbf77e01ecf348aacc37b5f2bce7782d92c538` | Usado por `1. Sesión-3.ipynb` (122-124) y `1. Sesión-4-workspace.ipynb` (68). Compatible 3.12. |

---

## 2. Tabla de Hallazgos

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion0/.DS_Store` | archivo | `sesion0/.DS_Store` (6148 bytes, sha256 `359776bde62408a8cc9ee4bc199f2f1671e04e68fd5febaaa9b418f1072008db`) | `ELIMINAR` | Eliminar archivo de metadatos macOS y asegurar `.DS_Store` en `.gitignore`. | alta |
| `sesion0/mortalidad_materna_02-14.zip` | archivo | ZIP contiene `mortalidad_materna_2002-2014.csv` (`sha256=3c547ad7a5c3e75a2572e84b56cac04e9ecac23033ae8f65ab7c4cf4c7d4a9e6`, idéntico al CSV en disco) y 0 referencias en `Version01`. | `ELIMINAR` | Eliminar duplicado comprimido (o conservar solo el CSV/ZIP con documentación y moverlo a `datos/` si se integrará a alguna sesión). | alta |
| `sesion0/mortalidad_materna_2002-2014.csv` | archivo | `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf1 in position 1`; abre con `latin-1` (`(15330, 58)`), 0 referencias en `Version01`. | `DATOS` | Documentar origen/licencia (SINAIS/SSA) y codificación `latin-1` (o convertir a UTF-8), o retirar si `sesion0/` no se usa en el curso. | alta |
| `sesion0/mortalidad_materna_2002-2014.xlsx` | archivo | Hoja `'mortalidad_materna_2002-2014.cs'`, `UserWarning: Unknown extension is not supported and will be removed`; difiere del CSV en 31 filas de `'Descripción de la escolaridad'` por espacios (`strip`). | `ELIMINAR` | Eliminar copia redundante en Excel y conservar una sola fuente canónica (CSV UTF-8 o ZIP) si se mantiene el dataset. | alta |
| `sesion1/intro/.ipynb_checkpoints` | archivo | `1. Sesión-1-checkpoint.ipynb` (21731 B) y `1. Sesión-3-checkpoint.ipynb` (58334 B) versionados en el repo. | `ELIMINAR` | Eliminar carpeta `.ipynb_checkpoints` y verificar que esté ignorada en `.gitignore`. | alta |
| `sesion1/Untitled.ipynb` | archivo | Nombre genérico `Untitled.ipynb`; 18 celdas de código, 0 de markdown, celdas vacías `0, 2, 7, 11, 17`, `execution_count` desordenados (`14..27`). | `REESCRIBIR` | Renombrar a un ejercicio guiado (p. ej. `2. Práctica-Encuesta.ipynb`) o unificar como ejercicio práctico al final de la sesión, limpiando celdas vacías y agregando objetivos y contexto. | alta |
| `sesion1/Untitled.ipynb` | metadata | `'kernelspec': {'display_name': 'ds', 'language': 'python', 'name': 'python3'}`, `'language_info': {'version': '3.14.1'}` | `ACTUALIZAR` | Normalizar `kernelspec` al estándar del entorno (`python3` / `ds-312` con Python 3.12). | alta |
| `sesion1/Untitled.ipynb` | celda 3 | `df_encuesta = pd.read_excel("Encuesta.xlsx", names = ["timestamp","dependencia","porque","problematicas","factor","programas","servicios","apoyo"])` | `CORREGIR` | Resolver ruta de forma robusta respecto al directorio del notebook (`Path("Encuesta.xlsx")` o `../datos/Encuesta.xlsx` si se reubica) y usar `header=0` explícito con nombres claros. | alta |
| `sesion1/Untitled.ipynb` | celdas 4, 5, 9 | `df_encuesta.head(5)` / `df_encuesta.tail(5)` / `print(columna_problematicas)` con salidas almacenadas de `Encuesta.xlsx`. | `DATOS` | Limpiar salidas almacenadas con respuestas individuales de `Encuesta.xlsx` (ver sección de PII) y evitar exponer registros crudos en salidas versionadas. | media |
| `sesion1/Untitled.ipynb` | celda 10 | `%matplotlib inline` | `ACTUALIZAR` | Retirar magic `%matplotlib inline` (innecesario en Jupyter moderno) e importar `matplotlib.pyplot as plt` explícitamente si se ajustan etiquetas de ejes. | alta |
| `sesion1/Untitled.ipynb` | celda 15..16 | `def graficar_conteo_problematicas(...): ... return "success"` y `graficar_conteo_problematicas(df_encuesta,"CENDI V")` | `CORREGIR` | Devolver `ax` o `None`, agregar título/etiquetas legibles (las respuestas son largas y saturan el eje X en `kind="bar"`, mejor `kind="barh"`). | media |
| `sesion1/intro/1. Sesión-1.ipynb` | metadata | `'language_info': {'name': 'python', 'version': '3.4.1'}` y 0 celdas con salidas ejecutadas. | `ACTUALIZAR` | Actualizar metadata a Python 3.12 y re-ejecutar limpiamente tras corregir errores de ejecución. | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celdas 2, 4, 6, 8, 11, 13, 14, 18 | `https://www.continuum.io/downloads`, `http://conda.pydata.org/docs/install/full.html`, `conda create -n programads anaconda`, `source activate programads`, `activate programads`, `IPython 3 (jupyter)` | `ACTUALIZAR` | Actualizar guía de instalación a `conda`/`mamba` moderno (`conda activate` / `mamba`), Python 3.12, JupyterLab/Notebook actual y enlaces vigentes (`docs.conda.io`, `jupyter.org`); preservar referencia histórica a `ricalanis`/`hackerschoolmty` como autoría. | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celdas 5, 8, 11, 13, 15 | Celdas de tipo `code` con `conda update conda`, `conda create -n programads anaconda`, `source activate programads`, `activate programads`, `jupyter notebook` -> `SyntaxError: invalid syntax` en Python. | `CORREGIR` | Convertir las 5 celdas a `markdown` con bloques `bash` (son instrucciones de terminal, no código Python ejecutable). | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celda 23 | `import pandas as pd\nimport numpy as np` (no se usan en ninguna celda del notebook). | `ELIMINAR` | Eliminar importaciones sin uso o explicar brevemente por qué se introducirán en sesiones posteriores. | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celda 39, 98, 99 | `comentariosNorte = [...]` (comentarios políticos de prensa mencionando Trump/guerra/programa nuclear) y `for comentario in comentariosNorte:` | `REESCRIBIR` | Sustituir ejemplo por textos neutros y pedagógicos para evitar contenido político/bélico innecesario en la intro básica. | media |
| `sesion1/intro/1. Sesión-1.ipynb` | celda 45 | `mi_tupla[0] = 2` (lanza `TypeError` sin capturar, detiene "Run All"). | `CORREGIR` | Envolver en `try/except TypeError as e: print(e)` con nota explicativa para permitir ejecución continua del notebook. | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celda 54..58 | Celda 54 define `comillas_dobles = "permite usar 'comillas' simples"` y celda 57 la reescribe a `'permite usar "comillas" simples'`. | `CORREGIR` | Renombrar variable o aclarar contraste entre comillas simples y dobles sin sobrescribir con un nombre contradictorio. | media |
| `sesion1/intro/1. Sesión-1.ipynb` | celda 101 | `contador = 0\nwhile True:\n    print(contador)\n    contador = contador + 1` | `CORREGIR` | **Bucle infinito** sin `break`: agregar condición de parada (`while contador < 5:` o `if contador >= 5: break`) para que "Run All" termine. | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celdas 0..102 | Ausencia de objetivos de aprendizaje, tips, ejercicios, glosario; celdas vacías `37, 53, 102`. | `REESCRIBIR` | Añadir objetivos, tips, ejercicios prácticos y glosario; eliminar celdas vacías. | alta |
| `sesion1/intro/1. Sesión-2.ipynb` | metadata | `'language_info': {'name': 'python', 'version': '3.5.1'}`, 18 celdas (muy breve y con `ec` dispersos). | `ACTUALIZAR` | Actualizar kernel a Python 3.12 y completar estructura pedagógica (objetivos, tips, ejercicios, glosario). | alta |
| `sesion1/intro/1. Sesión-2.ipynb` | celda 2 | `print("Hello, %s , From My Function!, I wish you %s" %(username, greeting))` | `ACTUALIZAR` | Modernizar formateo con f-strings (`f"..."`) además de mencionar `.format()` / `%`. | media |
| `sesion1/intro/1. Sesión-2.ipynb` | celda 4 | `#func(1, 2, 3, f=1)` ... `@connect_db def process(db, uid, gid): pass` (funciones definidas pero nunca invocadas; sin salidas). | `REESCRIBIR` | Dividir en celdas individuales con llamadas activas, explicación de `*args`, `**kwargs`, closures y decoradores. | alta |
| `sesion1/intro/1. Sesión-2.ipynb` | celdas 11, 12 | Celda 11 define `self.data = []` y `self._private_data = []` (sin `cls_list`); celda 12 ejecuta `mi_objeto.cls_list.append(1)` -> `AttributeError`. | `CORREGIR` | Corregir `MiClase` o celda 12 (`mi_objeto._private_data` o atributo de clase `cls_list = []` explícito) para eliminar el `AttributeError` en ejecución. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | metadata | `'language_info': {'name': 'python', 'version': '3.4.1'}` (aunque salidas de celdas 109 y 112 muestran `python3.5` / `cpython-35.pyc`). | `ACTUALIZAR` | Actualizar metadata a Python 3.12 y re-ejecutar limpiamente todas las celdas. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celda 16 | `try:\n    print(ricardo)\nexcept:\n    print("Se me cruzaron los cables!")` | `CORREGIR` | Evitar `except:` desnudo (PEP 8 E722); usar `except NameError:` y explicar por qué no capturar `BaseException`. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 20, 22, 57, 78, 85, 119 | Excepciones sin capturar (`raise Exception(...)`, `next(del_uno_al_diez_gen)`, `next(this_is_wrong)`, `conv.send("bye")`, `import frutas.naranjas`). | `CORREGIR` | Capturar con `try/except` didáctico (mostrando el mensaje de error sin abortar "Run All") o documentar explícitamente con manejo seguro. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 44, 71 | `import random` / `random.random()` / `random.randint(0, 2)` sin semilla (`random.seed(...)`). | `CORREGIR` | Fijar semilla reproducible (`random.seed(42)`) antes de las demostraciones aleatorias. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celda 45 | Celda `code` con `[<ACCION> for <VARIABLE_OPCIONAL> in <ITERADOR>]` -> `SyntaxError: invalid syntax`. | `CORREGIR` | Cambiar celda 45 a tipo `markdown` con bloque de código Python. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celda 50 | ` list(zip([1, 2, 3], [4, 5, 6]))` (espacio inicial) -> `IndentationError: unexpected indent` al compilar en Python. | `CORREGIR` | Quitar el espacio inicial de la línea. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celda 95 | `factorizador = lambda func, factor=10: ...` | `ACTUALIZAR` | Mantener la advertencia explícita `# no hagan esto` o mostrar la versión equivalente con `def` (PEP 8 E731). | media |
| `sesion1/intro/1. Sesión-3.ipynb` | celda 103 | `from enum import *` | `CORREGIR` | Evitar `from enum import *` (contradice la advertencia explícita de la celda 125 `evitar el uso de: from module import *`). | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 109, 111 | Salidas con rutas/usuario local del autor: `'/home/joe/anaconda3/envs/databootcamp/lib/python3.5'` y `-rw-rw-r-- 1 joe joe`. | `ACTUALIZAR` | Limpiar salidas antiguas del autor y re-ejecutar en entorno reproducible sin exponer rutas/usuarios personales si se sanitiza. | media |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 112, 114 | `!tree mipaquete` y `!tree nssample` | `CORREGIR` | Reemplazar `!tree` (comando externo no estándar en Windows/macOS limpio) por un snippet Python con `pathlib.Path.rglob`. | media |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 115..124 | `sys.path.append('nssample/part1')` ... depende de que el `cwd` sea `sesion1/intro/`. | `CORREGIR` | Validar/resolver `Path.cwd()` o buscar `nssample` relativo al directorio de trabajo con guarda de existencia antes de agregar a `sys.path`. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 127, 129 | `https://docs.python.org/3/library/distutils.html`, `from distutils.core import setup`, `cookiecutter/1.4.0`, `http://chardet.feedparser.org/` | `ACTUALIZAR` | **`distutils` fue eliminado de la stdlib en Python 3.12 (PEP 632)** (en `ds-312` solo resuelve vía shim de `setuptools._distutils`). Actualizar sección a `pyproject.toml` + `setuptools` / `pip` moderno. | alta |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | archivo | 71 celdas de código, 0 de markdown, nombre `-workspace.ipynb`, duplica en celdas 57..68 la demo de `mipaquete` y `nssample` de `1. Sesión-3.ipynb`. | `REESCRIBIR` | Consolidar contenido único útil (tuplas, slicing, `OrderedDict`, `Decimal`, iteración de dicts) en `1. Sesión-1`/`1. Sesión-2`/`1. Sesión-3` o convertir en notebook estructurado, y proponer borrado del `-workspace`. | alta |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | metadata | `'kernelspec': {'display_name': 'ds', 'language': 'python', 'name': 'python3'}`, `'language_info': {'version': '3.14.1'}` | `ACTUALIZAR` | Normalizar metadata al kernel Python 3.12 (`ds-312` / `python3`). | alta |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | celda 34 | `t is (1, 0)` -> en Python 3.12 emite `SyntaxWarning: "is" with 'tuple' literal. Did you mean "=="?` | `CORREGIR` | Cambiar por `t == (1, 0)` o explicar explícitamente la diferencia entre identidad `is` y `==` usando variables sin literal (o `id()`). | alta |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | celda 41 | `tupla_en_dict.g` -> `AttributeError: 'dict' object has no attribute 'g'` | `CORREGIR` | Completar (`tupla_en_dict.get('nomb')`) o eliminar celda incompleta. | alta |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | celdas 57, 61, 65 | `!tree mipaquete`, `!tree nssample/`, y salida en celda 65 con ruta absoluta local `'<RUTA_LOCAL_REPO>/sesion1/intro/nssample/part1/frutas/manzanas.py'`. | `CORREGIR` | Reemplazar `!tree` por Python `pathlib` y limpiar salida con ruta absoluta del usuario local. | alta |

---

## 3. Paquetes faltantes en `ds-312` vs librerías abandonadas / obsoletas

- **Paquetes requeridos por `sesion1/` y `sesion0/`:**
  - `pandas` (3.1.1 en `ds-312`) — instalado y funcional (`Encuesta.xlsx`, CSV/XLSX de `sesion0/`).
  - `openpyxl` (3.1.5 en `ds-312`) — instalado y funcional para ambos `.xlsx`.
  - `matplotlib` (3.11.2 en `ds-312`) — instalado y funcional para gráficas de `Untitled.ipynb`.
  - `numpy` (2.5.5 en `ds-312`) — instalado (importado sin uso en `1. Sesión-1.ipynb` celda 23).
  - Librería estándar (`math`, `functools`, `random`, `sys`, `collections`, `string`, `decimal`, `xml.etree`, `array`, `enum`, `webbrowser`) — toda presente en Python 3.12.
  - **Paquetes faltantes en `ds-312` para `sesion0/` y `sesion1/`:** **ninguno** para código Python de los notebooks. (Solo se observa el binario de SO `tree` en `!tree`, presente en `/usr/local/bin/tree` en esta máquina pero no garantizado en otros sistemas).
- **Librerías / herramientas obsoletas o removidas a sustituir:**
  - `distutils` (`from distutils.core import setup` en `1. Sesión-3.ipynb` celda 129 y enlace `https://docs.python.org/3/library/distutils.html` en celda 127): **removida de la biblioteca estándar en Python 3.12 (PEP 632)**; hoy solo funciona accidentalmente si `setuptools` está instalado (`setuptools._distutils`). Sustituir por empaquetado moderno con `pyproject.toml` + `setuptools`/`hatchling` y `pip install -e .` / `build`.
  - Comandos legacy de conda (`source activate programads`, `activate programads`, `conda create -n programads anaconda` en `1. Sesión-1.ipynb`): sustituir por `conda activate` / `mamba`.

---

## 4. Propuestas de borrado, movimiento o unificación (solo propuestas)

1. **Borrado de basura y duplicados:**
   - Eliminar `sesion0/.DS_Store`.
   - Eliminar `sesion1/intro/.ipynb_checkpoints/` (`1. Sesión-1-checkpoint.ipynb`, `1. Sesión-3-checkpoint.ipynb`).
   - Resolver duplicación en `sesion0/`: `mortalidad_materna_02-14.zip` y `mortalidad_materna_2002-2014.csv` son exactamente el mismo archivo (mismo CRC-32 y SHA-256), y `mortalidad_materna_2002-2014.xlsx` es una conversión con la hoja truncada `mortalidad_materna_2002-2014.cs` y 31 diferencias de espacios. Como ningún notebook de `Version01` los referencia, se propone:
     - **Opción A:** Archivar/eliminar `sesion0/` del curso si no forma parte de ninguna práctica activa, **o**
     - **Opción B:** Conservar un único archivo canónico UTF-8 (CSV o ZIP) en `sesion0/` (o `datos/`) con un `README.md` de origen/licencia y usarlo explícitamente en un notebook introductorio (p. ej. para sustituir o complementar `Encuesta.xlsx`).
2. **Unificación y reestructuración en `sesion1/`:**
   - **`sesion1/intro/1. Sesión-4-workspace.ipynb`:** Es un borrador de clase en vivo sin markdown que duplica la demo de `mipaquete` y `nssample` de `1. Sesión-3.ipynb` y añade ejemplos sueltos de tuplas, slicing, `Decimal` y `OrderedDict`. Se propone **integrar los ejemplos útiles** (tuplas, slicing, `Decimal`, `dict.items()`) en `1. Sesión-1.ipynb` / `1. Sesión-2.ipynb` y **eliminar** `1. Sesión-4-workspace.ipynb`.
   - **`sesion1/Untitled.ipynb`:** Renombrar a un nombre descriptivo (p. ej. `sesion1/1. Sesión-4-Análisis-Encuesta.ipynb` o `sesion1/intro/1. Sesión-4-Práctica-Pandas.ipynb`) con narrativa pedagógica, objetivos y limpieza de celdas vacías; o mover a una carpeta `sesion1/practica/` junto con `Encuesta.xlsx` (anonimizada).
   - **Preservar autoría original:** Mantener créditos a los autores/fuentes originales presentes en `1. Sesión-1.ipynb` (Ricardo Alanís / HackerSchool Mty, `ricalanis/Programa-Data-Science`, Jeff Hammerbacher quote) y notas del bootcamp (`Joel` / PyMTY).

---

## 5. Revisión de Datos Personales / Privacidad (PII)

- **`sesion1/Encuesta.xlsx`:**
  - Inspección estricta de esquema: 1 hoja (`Form Responses 1`), `43` filas x `8` columnas (`Timestamp`, `Dependencia`, y 6 preguntas sobre motivos, problemáticas, factores, programas de apoyo, servicios municipales y apoyos deseados para "Jefas de Hogar").
  - **Evaluación de riesgo:** Aunque no hay columnas explícitas de nombre, RFC, CURP, teléfono o correo, sí existen **cuasi-identificadores y respuestas sensibles en texto abierto**: la marca temporal exacta (`Timestamp` en `datetime64[us]`) combinada con el centro de trabajo (`Dependencia`, p. ej. `CENDI I`, `CENDI V`) y respuestas abiertas sobre problemáticas laborales/familiares y programas de apoyo en una muestra pequeña (`n=43`) permite re-identificación indirecta en el ámbito laboral.
  - Además, **`sesion1/Untitled.ipynb`** (celdas 4, 5 y 9) conserva salidas HTML/texto renderizadas de `head(5)`, `tail(5)` y `print(columna_problematicas)`.
  - **Recomendación:** Limpiar las salidas almacenadas de `Untitled.ipynb`, eliminar o generalizar `Timestamp` (p. ej. dejar solo fecha o ID sintético) si `Encuesta.xlsx` permanece en el repositorio público, o sustituirla por un dataset sintético/público documentado.
- **`sesion0/mortalidad_materna_2002-2014.csv` y `.xlsx`:**
  - `15,330` filas x `58` columnas con microdatos de defunciones maternas en México (fechas de nacimiento/defunción/certificación, edad, estado conyugal, ocupación, escolaridad, derechohabiencia, entidad/municipio/localidad de residencia y ocurrencia, causa CIE).
  - No contiene columnas de nombre, CURP ni RFC, y corresponde previsiblemente a datos abiertos de salud (SINAIS/SSA), pero carece de ficha técnica/licencia en el repositorio y contiene combinaciones de fecha + localidad + hora de defunción (cuasi-identificadores). Documentar fuente pública oficial o retirar si es huérfano.
- **Metadatos y nombres en notebooks:**
  - `1. Sesión-1.ipynb` celdas 34 y 62-63 contienen nombres de personas (`"ranulfo"`, `"jessy"`, `"edgar"`, `"Carl W. Handlin"`, `"Edgar Gútierrez"`).
  - `1. Sesión-3.ipynb` celdas 109 y 111 exponen rutas de usuario `/home/joe/...` y usuario Unix `joe`.
  - `1. Sesión-4-workspace.ipynb` celda 65 expone la ruta absoluta local `<HOME_USUARIO>/...`.
  - Se recomienda limpiar salidas con rutas personales y usar nombres ficticios genéricos en diccionarios de ejemplo.

---

## 6. Dependencias Externas (Red, Servicios, Descargas, Archivos Faltantes)

- **Archivos locales referenciados:**
  - `Encuesta.xlsx` en `sesion1/Untitled.ipynb` (celda 3): **presente** en `sesion1/Encuesta.xlsx`, pero depende de ejecutar el notebook con `cwd = sesion1/`.
  - `mipaquete/` y `nssample/part1..3` en `1. Sesión-3.ipynb` (celdas 112-124) y `1. Sesión-4-workspace.ipynb` (celdas 57-68): **presentes** en `sesion1/intro/`, pero dependen de ejecutar con `cwd = sesion1/intro/`.
  - No hay archivos faltantes referenciados por los notebooks de `sesion1/`.
- **URLs externas documentadas estáticamente (sin scraping ni peticiones activas):**
  - `1. Sesión-1.ipynb`:
    - Celda 2: `https://github.com/ricalanis/Programa-Data-Science`, `https://github.com/hackerschoolmty`
    - Celda 4: `https://www.continuum.io/downloads` (dominio legacy de Continuum Analytics, hoy `anaconda.com`), `http://conda.pydata.org/docs/install/full.html` (legacy `conda.pydata.org`)
    - Celda 6: `http://conda.pydata.org/docs/using/envs.html`
    - Celda 14: `http://jupyter.org/`
    - Celda 18: `http://nbviewer.jupyter.org/github/jupyter/notebook/blob/master/docs/source/examples/Notebook/Working%20With%20Markdown%20Cells.ipynb`
    - Celda 19: `https://en.wikibooks.org/wiki/LaTeX/Mathematics`
    - Celda 20: `https://www.python.org/downloads/`
    - Celda 21: `https://www.quora.com/Why-is-Python-a-language-of-choice-for-data-scientists`
  - `1. Sesión-3.ipynb`:
    - Celda 86: `http://www.dabeaz.com/coroutines/Coroutines.pdf`, `https://docs.python.org/3/library/asyncio.html`
    - Celda 101: `https://docs.python.org/3/library/`
    - Celda 127: `https://docs.python.org/3/library/distutils.html` (obsoleta en Python 3.12+), `https://setuptools.readthedocs.io/en/latest/`, `https://pypi.python.org/pypi/pip`, `https://pypi.python.org/pypi/cookiecutter/1.4.0`
    - Celda 129: `http://chardet.feedparser.org/` y `http://chardet.feedparser.org/download/python3-chardet-1.0.1.tgz` (ejemplo estático de `setup.py`, URL histórica).
- **Binarios externos de sistema:**
  - `!tree` en `1. Sesión-3.ipynb` (celdas 112, 114) y `1. Sesión-4-workspace.ipynb` (celdas 57, 61); `!ls -l` en `1. Sesión-3.ipynb` (celda 111).

---

## 7. Resumen de reescritura y verificación (Fase 3)

- **Estado:** Hecho (`sesion1` reescrita y verificada).
- **Notebooks reescritos y verificados (4):**
  1. `sesion1/intro/1. Sesión-1.ipynb` (56 celdas) -> salida ejecutada en `/tmp/verif_version01/sesion1/1. Sesión-1.ipynb`.
  2. `sesion1/intro/1. Sesión-2.ipynb` (26 celdas) -> salida ejecutada en `/tmp/verif_version01/sesion1/1. Sesión-2.ipynb`.
  3. `sesion1/intro/1. Sesión-3.ipynb` (46 celdas) -> salida ejecutada en `/tmp/verif_version01/sesion1/1. Sesión-3.ipynb`.
  4. `sesion1/1. Sesión-4 Práctica Encuesta.ipynb` (16 celdas) -> salida ejecutada en `/tmp/verif_version01/sesion1/1. Sesión-4 Práctica Encuesta.ipynb`.
- **Estándar aplicado en los 4 notebooks:**
  - `nbformat` 4.5 normalizado con `id` únicos y `nbformat.validate` sin errores ni warnings.
  - Metadata unificada a `kernelspec`: `Python 3.12 (ds-312)` (`name: ds-312`) y `language_info.version: 3.12`.
  - Archivos guardados con `outputs = []`, `execution_count = None`, sin celdas vacías ni rutas absolutas (`<HOME_MACOS>/`, `/home/`, `C:\`).
  - Secciones pedagógicas obligatorias incluidas en español: **Objetivos de la sesión**, **Tips** contextuales, **Conceptos básicos y complementarios**, **Glosario** y **Qué cambió respecto a la versión original**, preservando la autoría original (Ricardo Alanís / HackerSchool Mty, cita de Jeff Hammerbacher).
- **Resultado de `ruff check sesion1/`:** **0 errores** en los 4 notebooks y en los módulos Python auxiliares (`sesion1/intro/mipaquete/*.py`, `sesion1/intro/nssample/part*/frutas/*.py`), tras retirar bits ejecutables innecesarios (`EXE002`) y modernizar sintaxis/imports.
- **Cambios principales y variaciones numéricas/de salida:**
  - `1. Sesión-1.ipynb`: 5 celdas CLI convertidas a Markdown (`mamba`/`conda`, Python 3.12); `while True:` acotado a `contador < 5` (imprime `0..4` en lugar de ciclo infinito); `mi_tupla[0] = 2` envuelto en `try/except TypeError`; eliminados `import pandas as pd` / `import numpy as np` sin uso; resuelta contradicción de `comillas_dobles`; ejemplo `comentariosNorte` y nombres personales reemplazados por textos cívicos/genéricos neutros; integrados ejemplos de slicing, raw strings, `divmod`, tuplas con listas internas y `hash()` desde el workspace de referencia.
  - `1. Sesión-2.ipynb`: `hola_usuario` migrado a f-strings; activadas y divididas en celdas ejecutables las demos de `*args`, `**kwargs` (corrigiendo la llamada duplicada de `nombre` con demostración en `try/except TypeError`), closures (`externo`, `suma_parcial`) y decorador `connect_db` (agregando `return wrapper` faltante); integrados `Decimal` (`0.1 + 0.2 = 0.3` exacto) y `OrderedDict`; corregido `AttributeError` en `MiClase` definiendo `cls_list: ClassVar[list[int]] = []`.
  - `1. Sesión-3.ipynb`: convertida a Markdown la sintaxis abstracta de list comprehension; corregido `IndentationError` en `zip`; reemplazado `except:` desnudo por `except NameError:` y `from enum import *` por `from enum import Enum`; envueltas excepciones didácticas (`raise ... from err`, `StopIteration`, `ValueError` en `own_range`, `import frutas.naranjas` previo a `part2`) en `try/except`; fijado `random.seed(42)` para reproducibilidad en `diez_random` y `conversation()`; sustituidos `!tree` / `!ls -l` por `mostrar_arbol()` con `pathlib.Path` y validación previa de `BASE_INTRO`/`nssample` antes de `sys.path`; sección final de `distutils` (eliminado en Python 3.12, PEP 632) actualizada a `pyproject.toml` + `setuptools` + `pip install -e .`.
  - `1. Sesión-4 Práctica Encuesta.ipynb`: lectura portable con `Path("Encuesta.xlsx")` y `header=0, names=COLUMNAS` acorde al archivo anonimizado (`id_respuesta`, 43 filas x 8 columnas); eliminadas celdas vacías, `%matplotlib inline` y salidas/impresiones de respuestas individuales crudas (`head`, `tail`, `print(columna_problematicas)`); agregados resúmenes (`shape`, `info()`, `nunique()`, `value_counts()`) y gráfica `barh` legible (`textwrap.fill`, títulos y ejes) retornando `Axes` en `graficar_conteo_problematicas`.
- **Celdas con red o servicios externos:** **Ninguna** celda de código realiza peticiones de red ni depende de servicios externos; los enlaces documentales en Markdown son puramente informativos y todos los notebooks se ejecutan de principio a fin sin conexión.


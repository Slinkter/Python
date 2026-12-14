# Diagnóstico Consolidado — `Datajupyer/Version01` (Fases 0 y 1)

- **Repositorio / Rama:** `Datajupyer/Version01` (`modernizacion-2026`)
- **Entorno base evaluado (`ds-312`):** Python `3.12.16`, pandas `3.1.1`, numpy `2.5.5`, scikit-learn `1.9.1`, scipy `1.18.1`, matplotlib `3.11.2`, seaborn `0.13.2`, sqlalchemy `2.1.9`, statsmodels `0.15.0`, openpyxl `3.1.5`, beautifulsoup4 `4.15.0`, requests `2.34.2`, pyarrow `26.0.1`, ipywidgets `8.1.9`, nbformat `5.11.1`, plotly `7.2.0` (registrado en [`environment.yml`](environment.yml)).
- **Alcance auditado (solo lectura):** `sesion0/` a `sesion6/` (**35 notebooks activos**, 100% válidos bajo `nbformat.validate`).
- **Informes detallados por sesión:**
  - [`informes/sesion1.md`](informes/sesion1.md) (incluye `sesion0/` + `sesion1/`)
  - [`informes/sesion2.md`](informes/sesion2.md) (`sesion2/`)
  - [`informes/sesion3.md`](informes/sesion3.md) (`sesion3/`)
  - [`informes/sesion4.md`](informes/sesion4.md) (`sesion4/`)
  - [`informes/sesion5.md`](informes/sesion5.md) (`sesion5/`)
  - [`informes/sesion6.md`](informes/sesion6.md) (`sesion6/`)

---

## 1. Resumen ejecutivo y estado de problemas iniciales

Los **35 notebooks** activos del curso pasan `nbformat.validate` en `ds-312`, pero la mayoría **no puede ejecutarse en limpio** por kernels Python 2.7, sintaxis obsoleta (`print ...`, `raw_input`, `open(..., 'rU')`), APIs eliminadas en pandas 3.1 / scikit-learn 1.9 / matplotlib 3.11 / scipy 1.18, librerías abandonadas (`dryscrape`, `tflearn`, `camplight`, `descartes`), paquetes ausentes en `ds-312`, rutas/archivos inexistentes, servicios externos caídos y riesgos de privacidad (PII) en salidas guardadas o datasets huérfanos.

### Contrastación de los 13 problemas iniciales (`PROMPT_MODERNIZACION.md` §2)

| # | Problema reportado | Estado | Evidencia literal verificada |
|---|---|---|---|
| 1 | Kernel Python 2.7 (7 notebooks) | **Confirmado (7 exactos)** | `"name": "python2"` (`2.7.9`/`2.7.10`) en `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb`, `sesion5/` (3 notebooks: `PythonRegression`, `PythonClassification`, `PythonClustering`) y `sesion6/` (3 notebooks: `PythonClassification`, `PythonClustering`, `scikit-learn-svm`). Además hay otros notebooks con metadata antigua `3.4.x`/`3.5.1` o experimental `3.13.13`/`3.14.1`. |
| 2 | `sklearn.cross_validation`, eliminado | **Confirmado** | `from sklearn.cross_validation import ...` en `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` (celdas 15, 36; también `sklearn.lda`, `sklearn.qda`), `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` (celda 16) y `sesion6/ML-CSCE-685-...ipynb` (celda 11). |
| 3 | `.ix`, eliminado de pandas | **Confirmado** | `graffiti.ix[0]` en `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` (celda 38); `cities.ix[...]` / `citiesTest.ix[...]` / `playersTest.ix[...]` en 9 celdas de `sesion5/PythonClassification.ipynb` y `sesion6/PythonClassification.ipynb` (`celdas 3, 11, 16, 18, 20, 22, 23, 25, 27`). |
| 4 | `raw_input`; `open(..., 'rU')` (falla desde Python 3.11) | **Confirmado** | `raw_input(...)` en `sesion5/PythonRegression.ipynb` (celda 11); `open(..., 'rU')` en `sesion5/` (`PythonRegression` celdas 3, 14; `PythonClassification` celdas 3, 15; `PythonClustering` celdas 3, 8) y `sesion6/` (`PythonClassification`, `PythonClustering`). |
| 5 | Librerías abandonadas: `dryscrape`, `tflearn` | **Confirmado (+ otras)** | `import dryscrape` en `sesion3/selenium-dryscrape/Dryscrape.ipynb` (celda 0); `import tflearn` en `sesion6/Neural-Networks-with-TensorFlow.ipynb` (celda 62, además de TF 0.x/1.x). También se hallaron `camplight` (`sesion3/NLTK/NLP.ipynb`), `geometryIO` (`sesion4/3 .- Sesion 3...`), `descartes` y `pattern` (ZIP `sesion2/`). |
| 6 | URL de Heroku (plan gratuito cerrado en 2022), probablemente caída | **Confirmado (`HTTP/2 404`)** | `https://damp-spire-78293.herokuapp.com/sentiment` en `sesion3/Untitled.ipynb` (celdas 1, 3) y `sesion3/flask/app.py` (línea 6). Verificado con `curl -sS -I --max-time 5`: devuelve `HTTP/2 404`. |
| 7 | Requiere un servidor MongoDB local | **Confirmado** | `from pymongo import MongoClient` / `client = MongoClient()` / `db = client.db.queue` en `sesion3/DatabaseConnectors/PyMongo.ipynb` (celda 0). Además `pymongo` no está instalado en `ds-312`. |
| 8 | Falta `transcript.july` | **Confirmado** | `fopen = open('transcript.july','r')` en `sesion3/NLTK/NLP.ipynb` (celda 81): el archivo no existe en `sesion3/NLTK/` (tampoco existe `sesion3/NLTK/imgs/`). |
| 9 | Posible archivo faltante `pedidos.csv` (ver si el notebook lo genera) | **Matizado (generado como fallback)** | `sesion2/.../Fuentes de datos.ipynb` (celda 9) genera `./data_cache/pedidos.parquet` cuando está `pyarrow`/`fastparquet`, y solo escribe `pedidos.csv` en el bloque `except ImportError`. En `ds-312` (`pyarrow 26.0.1`) no se requiere `pedidos.csv`. |
| 10 | Archivos idénticos duplicados: 2 notebooks y 2 CSV | **Confirmado por SHA-256** | `sesion5/` y `sesion6/` comparten exactamente `PythonClassification.ipynb` (`f9b3e1b6...`), `PythonClustering.ipynb` (`b036d253...`), `Cities.csv` (`a63add9d...`) y `Players.csv` (`9fd605e5...`). Además, `sesion3/flask/project_name` es copia idéntica (207 archivos) de `sesion3/django/project_name`, y `FL_insurance_sample.csv` está duplicado dentro de `sesion2`. |
| 11 | ZIP de 105 MB que parece duplicar la carpeta descomprimida | **Matizado (NO es 100% duplicado)** | `sesion2/2.- Scientific Python Stack y Big Data Engineering.zip` (`104,691,116` B) coincide byte a byte en las 18 imágenes de `img/` y 3 archivos de `data/`, **pero los 8 notebooks compartidos difieren por completo**: la carpeta contiene versiones recortadas/reescritas (p. ej. `SciPy` pasó de 54 celdas/766 KB en ZIP a 9 celdas/6.8 KB). **No borrar el ZIP sin rescatar/fusionar antes su contenido.** |
| 12 | Notebooks `Untitled` y `workspace` sin nombre ni narrativa | **Confirmado** | `sesion1/Untitled.ipynb`, `sesion1/intro/1. Sesión-4-workspace.ipynb`, `sesion2/Untitled.ipynb`, `sesion2/untitled.py` (0 B), `sesion2/.../workspace.ipynb`, `sesion2/.../workspace2.ipynb`, `sesion3/Untitled.ipynb`, `sesion3/selenium-dryscrape/Untitled.ipynb`. |
| 13 | `train.csv` (Titanic, 891 filas) presente en dos sitios | **Confirmado (mismos datos, CRLF vs LF)** | `sesion2/.../train.csv` (`61,194` B, SHA `7d118fef...`, 892 líneas `CRLF`) y `sesion4/train.csv` (`60,302` B, SHA `4a437fde...`, 892 líneas `LF`) tienen `DataFrame.equals() == True` (`891 x 12`). |

Adicionalmente, el diagnóstico detectó **hallazgos críticos no previstos en la lista inicial**:
- **PII real en salidas e imágenes versionadas:** `sesion3/selenium-dryscrape/Dryscrape.ipynb` (celda 12) y los 6 PNG `output_dryscrape_*.png` contienen datos personales reales de personas reportadas como extraviadas; `sesion1/Untitled.ipynb` conserva salidas de `sesion1/Encuesta.xlsx` (`43 x 8` con `Timestamp` + `Dependencia` + texto abierto); y `sesion2/PAGOS_ENERO_2017.xlsx` / `Formato_27_Art._70_contratos_Enero_2017.xlsx` son huérfanos con potencial PII municipal.
- **Duplicado oculto en `sesion0/`:** `mortalidad_materna_02-14.zip` contiene exactamente el mismo CSV (`mortalidad_materna_2002-2014.csv`, `15330 x 58`, `latin-1`) y coexiste con `.xlsx`; ninguno es referenciado en `Version01`.
- **Enlace roto UCI:** `pima-indians-diabetes.data` en `sesion6/ML-CSCE-685-...ipynb` (celda 18) devuelve **HTTP 404**, y `datasciencetoolkit.org` en `sesion4/3 .- Sesion 3...` (celda 33) devuelve **HTTP 403**.
- **Checkpoints y `.DS_Store` versionados:** 23 archivos `*-checkpoint.ipynb` (incluyendo huérfanos `SQLAlchemy-checkpoint.ipynb` en `sesion3/` y `PythonRegression-checkpoint.ipynb` en `sesion6/`) y 9 `.DS_Store`.

---

## 2. Inventario consolidado por sesión

| Sesión | Notebooks activos | Checkpoints (`.ipynb_checkpoints`) | Scripts `.py` | Datasets / Otros | Kernels presentes | Informe |
|---|---:|---:|---:|---|---|---|
| `sesion0` | 0 | 0 | 0 | 1 ZIP, 1 CSV, 1 XLSX, 1 `.DS_Store` (todos huérfanos) | N/A | [`sesion1.md`](informes/sesion1.md) |
| `sesion1` | 5 | 2 | 5 (`mipaquete/`, `nssample/`) | 1 XLSX (`Encuesta.xlsx`, 43×8) | `python3` (`3.4.1`, `3.5.1`), `ds` (`3.14.1`) | [`sesion1.md`](informes/sesion1.md) |
| `sesion2` | 12 | 5 | 1 (`untitled.py`, 0 B) | 1 ZIP (104.7 MB), 9 archivos datos (2 XLSX, 5 CSV, 1 XLS, 1 SQLite), 18 `img/`, 2 `.DS_Store` | `python3` (`3.4.1`, `3.12`, `3.12.16`, `3.13.13`), `mamba314` (`3.14.1`) | [`sesion2.md`](informes/sesion2.md) |
| `sesion3` | 6 | 8 | `flask/app.py` + `django/project_name` + copia en `flask/project_name` | 6 PNG (`output_dryscrape_*.png`), 2 dirs vacíos (`dora-ladoctora`, `precios-del-dia`), 3 `.DS_Store` | `python3` (`3.4.1`) | [`sesion3.md`](informes/sesion3.md) |
| `sesion4` | 3 | 2 | 0 | 7 CSV, 1 `.h5` huérfano (`NYC-311-ServiceRequests.h5`), `probfunc.png`, `osm.html`, 2 `.DS_Store` | `python2` (`2.7.10`), `python3` (`3.4.1`) | [`sesion4.md`](informes/sesion4.md) |
| `sesion5` | 3 | 3 | 0 | 2 CSV (`Cities.csv`, `Players.csv`) | `python2` (`2.7.10`) | [`sesion5.md`](informes/sesion5.md) |
| `sesion6` | 6 | 5 | 0 | 2 CSV (`Cities.csv`, `Players.csv`), `data/stopwords_en.txt`, 1 `.DS_Store` | `python2` (`2.7.9`, `2.7.10`), `python3` (`3.4.1`, `3.4.3`) | [`sesion6.md`](informes/sesion6.md) |
| **Total** | **35** | **25** *(23 en sesiones + 2 en `sesion2` raíz/ZIP)* | **7+plantillas** | **25+ datasets/recursos** | 7 `python2`, 28 `python3`/custom | 6 informes |

> Nota sobre checkpoints: el conteo exacto en disco es `2` (`sesion1`) + `5` (`sesion2`, más 1 dentro del ZIP) + `8` (`sesion3`) + `2` (`sesion4`) + `3` (`sesion5`) + `5` (`sesion6`) = **25** archivos en `.ipynb_checkpoints/` (24 `.ipynb` + 1 `untitled-checkpoint.py`). Todos los 35 notebooks activos pasaron `nbformat.validate` (7 notebooks `4.5` en `sesion2/` emiten `MissingIDFieldWarning`).

---

## 3. Hallazgos consolidados por sesión

Los inventarios completos celda por celda están en `informes/sesion1.md`–`informes/sesion6.md`. A continuación se consolidan los hallazgos clave accionables con evidencia literal en formato estándar:

### 3.1 `sesion0` y `sesion1`

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion0/mortalidad_materna_02-14.zip` | archivo | ZIP contiene `mortalidad_materna_2002-2014.csv` (`sha256=3c547ad7a5c3e75a2572e84b56cac04e9ecac23033ae8f65ab7c4cf4c7d4a9e6`, idéntico al CSV en disco) y 0 referencias en `Version01`. | ELIMINAR | Eliminar duplicado comprimido (y decidir en Fase 2 si `sesion0/` se archiva o se integra con origen documentado). | alta |
| `sesion0/mortalidad_materna_2002-2014.csv` | archivo | `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf1 in position 1`; abre con `latin-1` (`(15330, 58)`), 0 referencias en `Version01`. | DATOS | Si se conserva, recodificar a UTF-8 y documentar fuente SINAIS/SSA; `mortalidad_materna_2002-2014.xlsx` difiere en 31 filas por espacios laterales (`ELIMINAR` copia Excel redundante). | alta |
| `sesion1/Untitled.ipynb` | archivo / celdas 3..5, 9, 15..16 | Nombre genérico; `pd.read_excel("Encuesta.xlsx", ...)`; salidas guardadas de `head(5)`/`tail(5)`/`print(columna_problematicas)`; `def graficar_conteo_problematicas(...): ... return "success"` | REESCRIBIR | Renombrar a práctica guiada, usar `Path` relativo, limpiar salidas con posibles cuasi-identificadores, corregir función gráfica y actualizar kernel a `ds-312`. | alta |
| `sesion1/intro/1. Sesión-1.ipynb` | celdas 5, 8, 11, 13, 15, 45, 101 | Celdas `code` con `conda update conda`, `source activate programads`, etc. (`SyntaxError`); celda 45 `mi_tupla[0] = 2` (`TypeError`); celda 101 `while True:` sin `break` (bucle infinito). | CORREGIR | Convertir las 5 celdas CLI a `markdown` actualizado (`mamba`/`conda`), capturar `TypeError` didácticamente y agregar condición de parada al `while`. | alta |
| `sesion1/intro/1. Sesión-2.ipynb` | celdas 2, 4, 11, 12 | `mi_objeto.cls_list.append(1)` cuando `MiClase` define `self.data`/`self._private_data` (`AttributeError`); funciones comentadas en celda 4. | CORREGIR | Corregir `MiClase`/llamada en celda 12, activar ejemplos de `*args`/`**kwargs`/decoradores y modernizar strings a f-strings. | alta |
| `sesion1/intro/1. Sesión-3.ipynb` | celdas 16, 20, 22, 44, 45, 50, 57, 71, 78, 85, 103, 115..124, 127, 129 | Celda 45 pseudocódigo `[<ACCION> ...]` (`SyntaxError`); celda 50 espacio inicial (`IndentationError`); excepciones sin capturar; `random` sin semilla; `from enum import *`; `from distutils.core import setup` (eliminado en 3.12); rutas `/home/joe/...`. | ACTUALIZAR | Corregir sintaxis/indentación, capturar excepciones didácticas, fijar `random.seed(42)`, migrar sección `distutils` a `pyproject.toml`/`setuptools` y limpiar salidas `/home/joe`. | alta |
| `sesion1/intro/1. Sesión-4-workspace.ipynb` | archivo / celdas 34, 41, 57..68 | 71 celdas `code`, 0 `markdown`; `t is (1, 0)` (`SyntaxWarning`); `tupla_en_dict.g` (`AttributeError`); salida con ruta `<HOME_USUARIO>/...`; duplica demo `mipaquete`/`nssample`. | ELIMINAR | Rescatar ejemplos útiles (tuplas, `Decimal`, `OrderedDict`) en `Sesión-1..3` y eliminar el `-workspace`. | alta |

### 3.2 `sesion2`

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion2/2.- Scientific Python Stack y Big Data Engineering.zip` | archivo | `104,691,116` B; 21 archivos (`img/`, `data/`) idénticos a carpeta, pero los 8 notebooks compartidos difieren por completo (`SciPy` 54 vs 9 celdas; `Fuentes` 42 vs 11 celdas). | REESCRIBIR | Rescatar y fusionar el contenido pedagógico original del ZIP con los notebooks modernos de la carpeta (usando los datasets locales e `img/`) antes de eliminar el ZIP. | alta |
| `sesion2/.../2.- Sesión 1 Scientific Python Stack.ipynb` | celdas 4, 11..25, 36, 63, 71, 83, 91 | Comandos shell sin `!` y `%%cmd` Windows; `y * y` entre listas (`TypeError`); `pd.DataFrame.from_csv("train.csv")` eliminado en pandas >=1.0; `data.corr()` sin `numeric_only=True` (`ValueError`). | CORREGIR | Convertir CLI a markdown/multiplataforma, capturar `TypeError`, cambiar a `pd.read_csv(..., numeric_only=True)` y separar variables `FL_insurance_sample` vs `train`. | alta |
| `sesion2/.../Fuentes de datos.ipynb`, `Introducción al ecosistema SciPy.ipynb`, `Regex.ipynb`, `SQL.ipynb`, `Reto Kaggle.ipynb`, `Tidy Data.ipynb`, `Web Scraping - BeautifulSoup4.ipynb`, `ResumendeSciPyStack.ipynb` | metadata / celdas | 7 notebooks `nbformat 4.5` con `MissingIDFieldWarning`; versiones recortadas respecto al ZIP dejando huérfanas 18 `img/`, `Spreadsheet-500000-rows.csv` (`ISO-8859-1`) y `veekun-pokedex.sqlite`. | REESCRIBIR | Normalizar IDs de celdas (`nbformat`), fusionar prácticas del ZIP adaptadas a `ds-312` (`sqlite3`/`sqlalchemy 2.1`, `plotly`, `pyarrow`/Parquet, HTML offline) y actualizar `np.random.default_rng(42)`. | alta |
| `sesion2/Untitled.ipynb`, `sesion2/untitled.py`, `sesion2/.../workspace.ipynb`, `workspace2.ipynb` | archivo / celdas | `Untitled.ipynb` (scraping MercadoLibre sin timeout + `findAll`); `untitled.py` (0 B); `workspace.ipynb` (`os.chdir(r'C:\Users\LJCR\...')`, `inplace=true`); `workspace2.ipynb` (`!conda install - conda-forge pint`, `import pint`). | ELIMINAR | Eliminar estos 4 archivos borradores/huérfanos tras rescatar si procede `%timeit` de `workspace2.ipynb`. | alta |
| `sesion2/.../FL_insurance_sample.csv` | archivo | SHA-256 `8a8b6aa442aa6e28cd46d1809f97706c5a82f0ab59ebe233b0ec54938647261a` idéntico a `data/FL_insurance_sample.csv`. | DATOS | Eliminar la copia en raíz de subcarpeta y dejar únicamente `data/FL_insurance_sample.csv`. | alta |
| `sesion2/.../data.xls` | archivo | Cabecera OLE2; `ImportError: Install xlrd >= 2.0.2 for xls Excel support` (huérfano). | DATOS | Convertir a `.xlsx`/`.csv` o eliminar si no se usa en ningún notebook (evita requerir `xlrd` para un huérfano, salvo que se apruebe instalar `xlrd`). | alta |
| `sesion2/PAGOS_ENERO_2017.xlsx`, `Formato_27_Art._70_contratos_Enero_2017.xlsx`, `magic.csv`, `hola.csv` | archivo | Datasets huérfanos sin referencias; los dos `.xlsx` tienen riesgo PII medio/alto (ver §6). | DATOS | Retirar o anonimizar/documentar explícitamente en Fase 2. | alta |

### 3.3 `sesion3`

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion3/Untitled.ipynb` y `sesion3/flask/app.py` | celdas 1, 3 / líneas 5-13 | `https://damp-spire-78293.herokuapp.com/sentiment` -> `HTTP/2 404`; `flask` no instalado en `ds-312`. | REESCRIBIR | Renombrar `Untitled.ipynb`, agregar alternativa local (modelo/regla local o servicio Flask optativo con `timeout=` y `params=`). | alta |
| `sesion3/flask/project_name` | archivo | `diff -r -q sesion3/django/project_name sesion3/flask/project_name` -> idéntico (`207` archivos, `2,536,664` bytes). | ELIMINAR | Eliminar copia accidental de plantilla Django 1.10 dentro de `flask/`. | alta |
| `sesion3/django/project_name` | archivo | `Django==1.10`, `Fabric==1.12.0`, `pycrypto==2.6.1`, `Compatible with python 2.7 and 3.4`. | ACTUALIZAR | Conservar solo como referencia histórica documentada en `README` de `sesion3/` o retirar si Django sale del alcance. | alta |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | celdas 0, 6, 8 | `from pymongo import MongoClient` (`ModuleNotFoundError`), exige daemon local `localhost:27017` `db.queue`; `BeautifulSoup(content.content)` sin parser + `findAll`. | REESCRIBIR | Documentar requisito opcional de MongoDB + `pymongo` (o alternativa `sqlite3` local reproducible), añadir `"html.parser"`, `find_all` y `timeout=`. | alta |
| `sesion3/DatabaseConnectors/dora-ladoctora`, `sesion3/scrapy/precios-del-dia` | archivo | `ls -la` -> `total 0` (directorios vacíos no rastreados por Git). | ELIMINAR | Eliminar ambos directorios vacíos (o confirmar si el propietario tiene los repositorios locales aparte). | alta |
| `sesion3/NLTK/NLP.ipynb` | celdas 8, 26-27, 32, 50-51, 62, 74-78, 81, 90-91, 115-116, 125 | `nltk` y `camplight` faltan en `ds-312`; faltan `transcript.july` y `imgs/`; `print` Py2; `wn.synsets(...)[0].definition` sin `()`; `freq_dist.inc()`; `len(neg_feats)*3/4` en slicing; `words_in_corpora.keys()[:1500]`; `classifier.`; fuga `train[:350]`/`test[150:]`. | CORREGIR | Instalar `nltk` en `ds-312`, eliminar bloque privado Campfire, sustituir `transcript.july` por corpus/texto reproducible del repo, corregir APIs NLTK 3 y Python 3.12, fijar `random.seed(42)` y preservar autoría de Luciano M. Guasco. | alta |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | celdas 15, 23, 24, 31, 35, 36 | `from sklearn.cross_validation import ...`, `from sklearn.lda import LDA`, `from sklearn.qda import QDA` (`ModuleNotFoundError`); `pylab`; falta `random_state`; output fuera de orden en celda 23. | CORREGIR | Migrar a `sklearn.model_selection` y `sklearn.discriminant_analysis`, sustituir `pylab` por `matplotlib.pyplot`, fijar `random_state=42` y re-ejecutar en orden. | alta |
| `sesion3/selenium-dryscrape/Dryscrape.ipynb`, `Untitled.ipynb`, `output_dryscrape_*.png` | celdas 0..21 / archivos | `dryscrape` abandonada; `selenium` ausente y API eliminada (`find_element_by_*`, `driver.find_element_` en celda 7, `NameError` en celda 1); salidas celda 12 y PNGs con **PII real de personas extraviadas** (`output_dryscrape_1.png` == `output_dryscrape_5.png`). | REESCRIBIR | Limpiar salidas y eliminar los 6 PNG con PII; unificar ambos notebooks usando `selenium` 4+ (o `playwright` / ejemplo HTML local sin PII). | alta |

### 3.4 `sesion4`

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion4/datasets/NYC-311-ServiceRequests.h5`, `sesion4/osm.html` | archivo | `.h5` (`2,441,960` B): `ImportError: Import pytables failed.` y **huérfano**; `osm.html` (`3,555` B): artefacto con CDN muerto `rawgit.com`. | ELIMINAR | Eliminar `.h5` huérfano y `osm.html` antiguo (evita instalar `tables`). | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | metadata / celdas 16, 26, 30, 47, 59, 71, 93-94, 120, 163, 168 | Kernel `python2` (`2.7.10`); `print values.median()`; `normed=True` (`AttributeError` en matplotlib 3.11); `data.mean()` / `.cov()` / `.corr()` sin `numeric_only=True` en pandas 3.1; `KeyboardInterrupt` guardado; sin semillas. | CORREGIR | Migrar a `ds-312`, `print(...)`, `density=True`, `numeric_only=True`, fijar `rng = np.random.default_rng(42)` / `random_state=42` y re-ejecutar limpio. | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celdas 0, 21, 52, 54, 55, 84, 119, 122 | Celda 21 `code` con texto español (`SyntaxError`); `del data["Name"]` (celda 52) antes de `data["Name"].unique()` (celda 55, `KeyError`); `df.Pclass` tras redefinir `df` (celda 84, `AttributeError`); `data.corr()` sin `numeric_only=True`; Bootstrap 3.3.6 CDN en Markdown. | CORREGIR | Convertir celda 21 a markdown, reordenar celda 55 antes del `del`, usar `data.Pclass` y `numeric_only=True`, quitar nota `Panels` y sustituir CDN Bootstrap por Markdown nativo. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | archivo / celdas 9, 14..30, 33, 35, 38, 42..48 | Nombre con espacio `3 .- Sesion 3...`; celda 9 omite 29/02/2012 (`476` vs `478`); celda 14 `KeyError: 'CustomerName'`; celda 15 `aggregate('sum')` falla en `datetime64`; celda 17 `SyntaxError`; 11 celdas con preguntas sin resolver; celda 33 `datasciencetoolkit.org` (`HTTP 403`); celda 35 `folium` + `.create_map()`; celda 38 `graffiti.ix[0]`; celda 43 duplicada; celdas 45/48 `geometryIO`/`osgeo`; celda 46 typo `ubwayXYValues`. | REESCRIBIR | Normalizar nombre de archivo, corregir lógica/errores pandas 3.1, completar ejercicios, reemplazar `datasciencetoolkit` + `folium` + `geometryIO` por alternativas offline/`plotly`/`scipy`+proyección métrica local en `ds-312`. | alta |

### 3.5 `sesion5` y `sesion6`

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion5/PythonClassification.ipynb`, `PythonClustering.ipynb`, `Cities.csv`, `Players.csv` vs `sesion6/*` | archivo | SHA-256 idénticos: `PythonClassification.ipynb` (`f9b3e1b6...`), `PythonClustering.ipynb` (`b036d253...`), `Cities.csv` (`a63add9d...`), `Players.csv` (`9fd605e5...`). | ELIMINAR | Unificar duplicados en Fase 2: dejar `PythonRegression.ipynb` en `sesion5/` y `PythonClassification.ipynb` + `PythonClustering.ipynb` en `sesion6/` (eliminando copias redundantes) o definir criterio de `datos/`. | alta |
| `sesion5/PythonRegression.ipynb` | metadata / celdas 1..3, 10..11, 13..18 | Kernel `python2` (`2.7.10`); `open('...','rU')` (`ValueError`); `print ...`; `raw_input(...)` bloqueante; `float(city.latitude)` (`TypeError` sobre `Series`); celda 13 vacía; ejercicios 15..18 sin código. | CORREGIR | Migrar a Python 3.12 (`pd.read_csv`), refactorizar `raw_input` a función `predecir_temperatura(...)` no bloqueante, usar `.iloc[0]` y completar ejercicios. | alta |
| `sesion5/PythonClassification.ipynb` (`== sesion6/`) | metadata / celdas 1..27 | Kernel `python2` (`2.7.10`); `open('...','rU')`; 9 celdas con `.ix[...]` (`AttributeError`); `print ...`; celdas borrador (`# Hola Mundo`, `numtrain`, `.78*numtest`); cortes secuenciales sin `random_state`. | REESCRIBIR | Limpiar celdas residuales, reemplazar `.ix` y bucles por `pd.cut` y `accuracy_score`, usar `train_test_split(..., stratify=..., random_state=42)` y semillas fijas en árboles/RF. | alta |
| `sesion5/PythonClustering.ipynb` (`== sesion6/`) | metadata / celdas 1..9 | Kernel `python2` (`2.7.10`); `open('...','rU')`; `print centroids`; `KMeans(10)` sin `random_state`; celdas 3..9 sin outputs. | ACTUALIZAR | Actualizar a Python 3.12 (`pd.read_csv`), `n_clusters=..., random_state=42`, `print(centroids)` y ejecutar en limpio. | alta |
| `sesion6/scikit-learn-svm.ipynb` | metadata / celdas 2, 5, 9, 13, 15, 17 | Kernel `python2` (`2.7.9`); `sklearn.datasets.samples_generator` (`ModuleNotFoundError`); `clf.decision_function([xi, yj])` 1D (`ValueError`); `from IPython.html.widgets import interact` + `kernel='linear'` inesperado; `azip=` typo. | CORREGIR | Migrar a `sklearn.datasets`, `ipywidgets`, entrada 2D `[[xi, yj]]`, corregir `azim=` y `random_state=42`. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celdas 4, 6, 16, 18, 20, 24..29, 36..38 | `%pylab inline`; `sklearn.cross_validation` (`ModuleNotFoundError`); `KFold(len(y), K, ...)` firma vieja; `HashingVectorizer(non_negative=True)`; `TfidfVectorizer(stop_words=set(...))` (`InvalidParameterError`); `.get_feature_names()` eliminado. | CORREGIR | Migrar a `sklearn.model_selection`, `alternate_sign=False`, pasar `stop_words` como `list`, usar `get_feature_names_out()` y documentar descarga `fetch_20newsgroups` (~14 MB). | alta |
| `sesion6/ML-CSCE-685-...ipynb` | celdas 5, 8, 10, 11, 18, 31 | `scipy.misc.comb` (`ImportError`); `sklearn.cross_validation` + `StratifiedKFold(y=..., n_folds=...)` + iteración directa; `base_estimator=` en Bagging/AdaBoost (`TypeError`); `metrics` sin importar (`NameError`); URL UCI `pima-indians-diabetes.data` devuelve **HTTP 404**. | CORREGIR | Usar `scipy.special.comb`, `StratifiedKFold(n_splits=10, ...).split(X, y)`, `estimator=tree`, importar `metrics`, y sustituir URL 404 de Pima por dataset válido/local. | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celdas 1..64 | `tensorflow` ausente y APIs TF 0.x/1.x (`tf.Session`, `tf.placeholder`, `tf.mul`, `initialize_all_variables`); **`tflearn` abandonada** + bug de shapes (`[None, 2914, 2914, 1]` y 10 clases vs 8); bug `np.split(..., 100)` en celda 60; `IPython.html.widgets`; enlaces `http://d.pr/...` (429). | REESCRIBIR | Definir stack en Fase 2 (instalar `tensorflow` 2.x para migrar a `tf.keras`, o sustituir por `MLPClassifier`/`pytorch`), corregir bug de mini-batch y enlaces Droplr. | alta |

---

## 4. Propuestas de borrado, movimiento y unificación de duplicados

*(Ningún archivo ha sido borrado ni movido todavía; todo requiere aprobación explícita del usuario antes de Fase 2).*

1. **Limpieza segura de artefactos sin valor pedagógico (recomendado aprobar en bloque):**
   - Eliminar los **25 archivos en `.ipynb_checkpoints/`** de `sesion1`–`sesion6` (incluidos los huérfanos `SQLAlchemy-checkpoint.ipynb` y `PythonRegression-checkpoint.ipynb`).
   - Eliminar los **9 archivos `.DS_Store`** (`sesion0`, `sesion2` x2, `sesion3` x3, `sesion4` x2, `sesion6`) y agregar `.DS_Store` y `.ipynb_checkpoints/` a `.gitignore`.
   - Eliminar los **2 directorios vacíos** no rastreados en `sesion3/`: `sesion3/DatabaseConnectors/dora-ladoctora` y `sesion3/scrapy/precios-del-dia`.
   - Eliminar archivos vacíos/generados obsoletos: `sesion2/untitled.py` (0 B), `sesion4/osm.html` (generado con `rawgit.com`), `sesion4/datasets/NYC-311-ServiceRequests.h5` (2.44 MB huérfano en PyTables).
   - Eliminar la copia involuntaria `sesion3/flask/project_name/` (207 archivos, 2.54 MB; copia exacta de `sesion3/django/project_name/`).
   - Eliminar las 6 capturas `sesion3/selenium-dryscrape/output_dryscrape_*.png` (contienen PII de personas extraviadas y `output_dryscrape_5.png` duplica a `output_dryscrape_1.png`).

2. **Borradores `Untitled` / `workspace` (propuesta por archivo):**
   - **Eliminar:** `sesion1/intro/1. Sesión-4-workspace.ipynb` (rescatando antes ejemplos útiles en `Sesión-1..3`), `sesion2/Untitled.ipynb`, `sesion2/.../workspace.ipynb`, `sesion2/.../workspace2.ipynb`.
   - **Renombrar y reescribir como práctica válida:** `sesion1/Untitled.ipynb` (p. ej. `sesion1/1. Sesión-4-Práctica-Encuesta.ipynb`, tras anonimizar/revisar PII), `sesion3/Untitled.ipynb` (p. ej. `sesion3/01_Cliente_API_Sentimiento.ipynb`), y unificar `sesion3/selenium-dryscrape/Dryscrape.ipynb` + `Untitled.ipynb` en un solo notebook moderno sin PII.
   - **Normalizar nombre:** `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` → `sesion4/3.- Sesión 3 Práctica de Análisis exploratorio.ipynb` (vía `git mv`).

3. **Unificación de duplicados y archivos grandes (`git mv` / eliminación tras rescate):**
   - **`sesion5/` = `sesion6/`:** Eliminar los duplicados `PythonClassification.ipynb`, `PythonClustering.ipynb`, `Cities.csv` y `Players.csv` de `sesion5/` y conservarlos en `sesion6/` (ML supervisado/no supervisado), dejando `PythonRegression.ipynb` en `sesion5/` (y sus CSV si `PythonRegression.ipynb` permanece ahí: **Decisión:** si `PythonRegression.ipynb` sigue en `sesion5/`, los notebooks en `sesion6/` pueden leer `../sesion5/Cities.csv` o mover ambos CSV a una carpeta compartida `datos/`/`sesion5/`).
   - **`sesion2/.../2.- Scientific Python Stack y Big Data Engineering.zip` (~104.7 MB):** **NO borrar en frío.** Primero fusionar el contenido pedagógico original del ZIP con los notebooks modernos en carpeta; después eliminar el `.zip`.
   - **`sesion2/.../FL_insurance_sample.csv`:** Eliminar la copia en `sesion2/2.- Scientific Python Stack y Big Data Engineering/FL_insurance_sample.csv` y conservar únicamente `.../data/FL_insurance_sample.csv` (mismo SHA-256 `8a8b6aa4...`).
   - **`train.csv` (Titanic, 891×12):** Presente en `sesion2/.../train.csv` (`CRLF`) y `sesion4/train.csv` (`LF`). Se propone conservar una copia canónica en `LF` o mantener copias locales solo si cada carpeta debe permanecer autocontenida (definir criterio único del curso).
   - **`sesion0/` (`mortalidad_materna_*`):** `mortalidad_materna_02-14.zip` duplica byte a byte el CSV, y el `.xlsx` es copia redundante con espacios extra. Proponer **eliminar `.zip` y `.xlsx`** y decidir si el `.csv` (recodificado a UTF-8) se conserva como dataset de referencia o se retira `sesion0/` al no usarse en ningún notebook.
   - **`sesion2/` datasets huérfanos:** Decidir destino de `PAGOS_ENERO_2017.xlsx`, `Formato_27_Art._70_contratos_Enero_2017.xlsx` (ambos con posible PII), `magic.csv`, `hola.csv` y `data.xls`.

---

## 5. Paquetes por instalar en `ds-312` y librerías abandonadas a sustituir

### 5.1 Paquetes faltantes en `ds-312`

| Paquete | Dónde se requiere | Clasificación | ¿Instalar en `ds-312`? |
|---|---|---|---|
| `ruff` | Requerido por `PROMPT_MODERNIZACION.md` (§5 y §6) para linting | Herramienta calidad | **Sí (obligatorio)** |
| `nltk` | `sesion3/NLTK/NLP.ipynb` | Librería NLP activa | **Sí** (si se conserva el notebook de NLTK, recomendado) |
| `lxml` | `sesion2` (`pd.read_html`), `sesion3` BS4 (opcional) | Parser HTML/XML | **Recomendado** (necesario si `Fuentes de datos.ipynb` usa `pd.read_html`, o sustituir por `html5lib`/`html.parser`) |
| `xlrd` (`>=2.0.2`) | `sesion2/.../data.xls` | Lector `.xls` legacy | **Opcional** (innecesario si se convierte `data.xls` a `.xlsx`/`.csv` o se elimina) |
| `tables` (PyTables) | `sesion4/datasets/NYC-311-ServiceRequests.h5` | HDF5 | **No** (el `.h5` es huérfano; usar `pyarrow`/Parquet ya instalado) |
| `selenium` (4.x) o `playwright` | `sesion3/selenium-dryscrape/` | Automatización navegador | **A decidir** (instalar `selenium` si se reescribe la práctica de scraping dinámico) |
| `flask` | `sesion3/flask/app.py` | Microframework web | **Opcional** (instalar solo si se mantiene ejecutable `app.py`) |
| `pymongo` | `sesion3/DatabaseConnectors/PyMongo.ipynb` | Conector MongoDB | **Opcional** (inútil sin servidor MongoDB en marcha; mejor alternativa/opcional) |
| `tensorflow` (`2.x`) | `sesion6/Neural-Networks-with-TensorFlow.ipynb` | Deep Learning | **A decidir** (instalar TF 2.x en `ds-312` para reescribir a `tf.keras`, o migrar notebook a `scikit-learn` `MLPClassifier` / PyTorch) |
| `folium`, `pint`, `psycopg2`, `bokeh`, `Cython`, `scrapy`, `django 1.10`, `h5py` | Varios (algunos solo en ZIP o plantillas 2016) | Varios | **No** (sustituibles por `plotly`, `sqlite3`, `sqlalchemy`, `pyarrow` ya en `ds-312`, o referencia histórica) |

**Comando base propuesto para `mamba install` (pendiente de aprobación; ajustar tras decidir `selenium`/`tensorflow`/`xlrd`):**
```bash
mamba install -n ds-312 -c conda-forge ruff nltk lxml
# Opcionales según decisión del usuario:
# + xlrd (si se conserva data.xls sin convertir)
# + selenium (si se mantiene scraping dinámico en sesion3)
# + flask (si se mantiene ejecutable sesion3/flask/app.py)
# + tensorflow (o pytorch) para sesion6/Neural-Networks-with-TensorFlow.ipynb
```

### 5.2 Librerías abandonadas o eliminadas a sustituir

| Librería / API obsoleta | Ubicación | Sustitución moderna propuesta |
|---|---|---|
| `dryscrape` | `sesion3/selenium-dryscrape/Dryscrape.ipynb` | `selenium` 4+ (o `playwright` / ejemplo HTML local) |
| `tflearn` (+ TF 0.x/1.x) | `sesion6/Neural-Networks-with-TensorFlow.ipynb` | `tf.keras` (TensorFlow 2.x) o `sklearn.neural_network.MLPClassifier` |
| `camplight` (Campfire 2013) | `sesion3/NLTK/NLP.ipynb` | Eliminar bloque privado; usar corpus de NLTK / texto local |
| `geometryIO` / `osgeo` | `sesion4/3 .- Sesion 3...` | Cálculo Haversine / proyección métrica local con `numpy`/`scipy` |
| `folium` (`0.1.x` `.create_map`) | `sesion4/3 .- Sesion 3...` | `plotly.express.scatter_map` (ya en `ds-312`) o gráfico `matplotlib` |
| `descartes` / `pattern` / `blaze` / `odo` / `theano` / `nose` | `sesion2` ZIP / texto | Eliminar o actualizar menciones a `dask`, `pytest`, `pytorch`/`jax`, `plotly` |
| `distutils` | `sesion1/intro/1. Sesión-3.ipynb` | `pyproject.toml` + `setuptools`/`pip` |
| `sklearn.cross_validation`, `sklearn.lda`, `sklearn.qda`, `sklearn.datasets.samples_generator` | `sesion3`, `sesion6` | `sklearn.model_selection`, `sklearn.discriminant_analysis`, `sklearn.datasets` |
| `IPython.html.widgets` | `sesion6` | `ipywidgets` (`8.1.9` ya en `ds-312`) |
| `DataFrame.ix`, `DataFrame.from_csv`, `Panel` | `sesion2`, `sesion4`, `sesion5`, `sesion6` | `.iloc`/`.loc`, `pd.read_csv`, `pd.cut` |
| `matplotlib` `normed=True` / `scipy.misc.comb` | `sesion4`, `sesion6` | `density=True` / `scipy.special.comb` |

---

## 6. Revisión de datos personales (PII)

*(Inspección realizada únicamente a nivel de esquemas, columnas, tipos y salidas ya guardadas en notebooks; no se volcaron registros personales).*

| Recurso | Hallazgo PII | Nivel de riesgo | Acción recomendada |
|---|---|---|---|
| `sesion3/selenium-dryscrape/Dryscrape.ipynb` (celda 12) + `output_dryscrape_*.png` | Salidas en caché y capturas de pantalla contienen datos reales del portal de personas extraviadas (nombre completo, edad, fecha, domicilio). | **CRÍTICO / ALTO** | **Limpiar inmediatamente** las salidas de la celda 12, eliminar los 6 PNGs y cambiar la práctica a un HTML local o sitio de pruebas sin PII. |
| `sesion2/PAGOS_ENERO_2017.xlsx` (huérfano) | 3 hojas de Tesorería Municipal de Monterrey (`CONTRATISTAS Y FDOS FED` 18×10, `GTS VARIOS` 443×10, `SERV PERS` 17×10); posible presencia de beneficiarios/personas físicas y pagos personales. | **MEDIO-ALTO** | Eliminar por ser huérfano (o anonimizar completamente antes de usarlo en el curso). |
| `sesion2/Formato_27_Art._70_contratos_Enero_2017.xlsx` (huérfano) | Formato 27 LGT Art. 70 Fr. XXVII (`Hoja1` 12×20); contratos/convenios que suelen incluir nombres de contratistas y funcionarios responsables. | **MEDIO** | Evaluar eliminación (es huérfano) o anonimización si se quiere usar como ejemplo de limpieza de Excel multi-cabecera. |
| `sesion1/Encuesta.xlsx` + salidas en `sesion1/Untitled.ipynb` | 43×8 sin nombre/RFC/correo directo, pero combina `Timestamp` exacto + `Dependencia` (`CENDI ...`) + respuestas abiertas (`n=43`, re-identificación indirecta). Salidas guardadas en `Untitled.ipynb` celdas 4, 5, 9. | **MEDIO** | Limpiar salidas almacenadas en `Untitled.ipynb`; eliminar/generalizar `Timestamp` o sustituir por encuesta sintética. |
| `sesion0/mortalidad_materna_2002-2014.*` (huérfano) | Microdatos de defunciones maternas (15,330×58; fechas, localidad, edad, ocupación, sin nombre/CURP). | **BAJO-MEDIO** | Documentar origen oficial SINAIS/SSA o retirar si `sesion0/` no se usa. |
| `sesion1/intro/1. Sesión-1.ipynb`, `Sesión-3.ipynb`, `Sesión-4-workspace.ipynb` | Nombres propios en ejemplos de diccionarios y rutas de usuario en salidas (`/home/joe/...`, `<HOME_USUARIO>/...`). | **BAJO** | Sanitizar rutas personales en salidas y reemplazar nombres reales por genéricos. |
| `sesion4/datasets/SampleBusiness-Customers.csv` | Columna `CustomerName` (500 filas, sin emails/teléfonos/direcciones); verificar en Fase 2 que sea puramente ficticia. | **BAJO** | Verificar que los nombres sean sintéticos y evitar impresiones masivas. |
| `Cities.csv`, `Players.csv`, `train.csv` (Titanic), `FL_insurance_sample.csv`, `Spreadsheet-500000-rows.csv`, `veekun-pokedex.sqlite`, `magic.csv`, `hola.csv`, `NYC-*` | Datos públicos abiertos, históricos (Titanic 1912) o sintéticos/deportivos. | **BAJO / NULO** | Sin restricciones especiales. |

---

## 7. Dependencias externas, red y servicios

- **Servicios caídos o inoperantes:**
  - `https://damp-spire-78293.herokuapp.com/sentiment` (`sesion3/Untitled.ipynb`, `flask/app.py`): **HTTP 404**.
  - `http://www.datasciencetoolkit.org/street2coordinates/` (`sesion4/3 .- Sesion 3...` celda 33): **HTTP 403** (discontinuado).
  - `https://archive.ics.uci.edu/ml/machine-learning-databases/pima-indians-diabetes/pima-indians-diabetes.data` (`sesion6/ML-CSCE-685...` celda 18): **HTTP 404**.
  - `https://commoncode.campfirenow.com` (`sesion3/NLTK/NLP.ipynb` celdas 74–76): servicio extinto y credenciales inexistentes.
  - `http://www.cns.gob.mx/extraviadosWeb/...` (`sesion3/selenium-dryscrape/`): portal gubernamental antiguo con PII.
  - `http://d.pr/i/9AMK+` (`sesion6/Neural-Networks-with-TensorFlow.ipynb`): **HTTP 429**.
  - CDN `rawgit.com` (`sesion4/osm.html`), Google Code (`nltk.googlecode.com` en `NLP.ipynb`), Bootstrap 3.3.6 / FontAwesome CDN en Markdown (`sesion4/3.- Sesión 2...`).
- **Infraestructura local ausente:**
  - MongoDB en `localhost:27017` (`db.queue`) para `sesion3/DatabaseConnectors/PyMongo.ipynb`.
  - PostgreSQL Docker Toolbox (`192.168.99.100:32768`) en el ZIP de `sesion2/SQL.ipynb`.
- **Archivos locales faltantes referenciados:**
  - `sesion3/NLTK/transcript.july` y carpeta `sesion3/NLTK/imgs/` (`NLP.ipynb`).
  - En ZIP `sesion2/Fuentes de datos.ipynb`: `data/FL_insurance_sample.xlsx` y `foo.h5`.
- **Descargas de red en ejecución:**
  - `fetch_20newsgroups` (~14 MB, `sesion6/Chapter 2`), `fetch_lfw_people` (~200 MB, `sesion6/Neural-Networks`), `wine.data`/`wdbc.data`/`german.data-numeric` de UCI (`sesion6/ML-CSCE-685`), corpus de `nltk.download(...)` (`sesion3/NLTK`), API del Banco Mundial (`sesion2/Fuentes de datos.ipynb`), `compras.imss.gob.mx` (`sesion3/PyMongo.ipynb`), scraping MercadoLibre (`sesion2/Untitled.ipynb`).

---

## 8. Decisiones requeridas para aprobar Fase 2 y Fase 3

Para pasar a **Fase 2 (Datos y rutas)** y **Fase 3 (Reescritura)**, por favor confirma o ajusta estas decisiones:

1. **Paquetes a instalar en `ds-312`:**
   - ¿Aprobado instalar `ruff`, `nltk` y `lxml`?
   - ¿Deseas también `selenium` (para `sesion3/selenium-dryscrape`), `flask` (para `sesion3/flask/app.py`), `xlrd` (o preferimos convertir/retirar `data.xls`), y qué stack prefieres para `sesion6/Neural-Networks-with-TensorFlow.ipynb` (`tensorflow` 2.x/`tf.keras`, `pytorch`, o reescribir con `MLPClassifier` de `scikit-learn`)?
2. **Borrados de basura, duplicados y PII (Fase 2):**
   - ¿Aprobado eliminar los **25 archivos `.ipynb_checkpoints/`**, **9 `.DS_Store`**, los **2 directorios vacíos** (`dora-ladoctora`, `precios-del-dia`), `sesion2/untitled.py`, `sesion4/osm.html`, `sesion4/datasets/NYC-311-ServiceRequests.h5`, `sesion3/flask/project_name/` (copia duplicada), `sesion2/.../FL_insurance_sample.csv` (duplicado en raíz), y limpiar las salidas/PNGs con PII de `sesion3/selenium-dryscrape/`?
3. **Borradores `Untitled` / `workspace`:**
   - ¿Aprobado eliminar `1. Sesión-4-workspace.ipynb` (tras integrar sus ejemplos útiles en `Sesión-1..3`), `sesion2/Untitled.ipynb`, `sesion2/.../workspace.ipynb` y `sesion2/.../workspace2.ipynb`, y renombrar/reescribir `sesion1/Untitled.ipynb` y `sesion3/Untitled.ipynb`?
4. **Rescate del ZIP de `sesion2` (~104.7 MB):**
   - ¿Aprobado fusionar primero las explicaciones/prácticas útiles de los 8 notebooks del `.zip` con los notebooks de la carpeta (usando los datasets locales e `img/`) y luego eliminar el `.zip`?
5. **Política de datasets duplicados y huérfanos con posible PII:**
   - `sesion5` = `sesion6`: ¿aprobado mover/conservar `PythonClassification.ipynb` y `PythonClustering.ipynb` solo en `sesion6/` (eliminando copias en `sesion5/`), y centralizar `Cities.csv`/`Players.csv` en una carpeta común o en `sesion5/`+`sesion6/`?
   - `train.csv` (`sesion2` y `sesion4`): ¿mantener copia local por sesión (normalizada a `LF`) o centralizar en `datos/` compartida?
   - `sesion2/PAGOS_ENERO_2017.xlsx`, `Formato_27_Art._70_contratos_Enero_2017.xlsx`, `magic.csv`, `hola.csv` y `sesion0/mortalidad_materna_*`: ¿se retiran del repo (por huérfanos/PII), o se conserva alguno limpio/anonimizado y documentado?
   - `sesion1/Encuesta.xlsx`: ¿se anonimiza (`Timestamp` fuera) para la práctica o se reemplaza por un dataset sintético equivalente?
6. **Subproyectos web en `sesion3/` (`django/project_name`, `PyMongo.ipynb`):**
   - ¿Conservamos `sesion3/django/project_name` como referencia histórica documentada en `README` (sin ejecutar) o lo eliminamos?
   - ¿Para `PyMongo.ipynb` dejamos la práctica documentada como opcional (requiere MongoDB local) con un equivalente en `sqlite3`/`json` ejecutable offline?

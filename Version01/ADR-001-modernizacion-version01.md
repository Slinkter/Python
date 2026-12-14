# ADR-001: Decisiones de Modernización de `Datajupyer/Version01` respecto a `master`

- **ID:** `ADR-001`
- **Estado:** Aceptado e implementado
- **Fecha:** 2026-12-13
- **Línea base comparada:** `master` (`a52d8ec`, `2026-12-13`) → `modernizacion-2026`
- **Alcance:** `Version01/` (`sesion0`–`sesion6`). Fuera de alcance: `Version02`, `Version03`, `Practiva`, `version04`.

---

## 1. Contexto

En la rama `master` (`a52d8ec`), `Version01` conservaba 35 notebooks del curso original (*Resolviendo Problemas Públicos por medio de Datos*) escritos entre Python 2.7 y 3.14. El diagnóstico técnico en [`DIAGNOSTICO.md`](DIAGNOSTICO.md) confirmó fallos críticos que impedían ejecutar el curso de forma limpia y segura:

- 7 notebooks con kernel Python 2.7 (`print ...`, `raw_input`, `open(..., 'rU')`, `from __future__ import division`).
- APIs eliminadas en versiones modernas (`pandas 3.1.1` sin `.ix` ni `DataFrame.from_csv` y con `numeric_only=True` explícito; `scikit-learn 1.9.1` sin `sklearn.cross_validation`, `lda`, `qda`, `samples_generator`, `base_estimator`, `non_negative`, `get_feature_names()`; `scipy 1.18.1` sin `scipy.misc.comb`; `matplotlib 3.11.2` sin `normed=True`; Python 3.12 sin `distutils`).
- Librerías abandonadas (`dryscrape`, `tflearn`, `camplight`, `geometryIO`, `descartes`, `pattern`).
- Servicios externos caídos o rotos (Heroku `HTTP/2 404`, `datasciencetoolkit.org` `HTTP 403`, UCI `pima-indians-diabetes.data` `HTTP 404`, Droplr `HTTP 429`).
- Archivos faltantes (`transcript.july`, `imgs/` en `sesion3/NLTK/`), archivo ZIP de 104.7 MB que no duplicaba sino difería de la carpeta descomprimida en `sesion2`, duplicados exactos entre `sesion5` y `sesion6` y dentro de `sesion2`/`sesion3`/`sesion0`.
- Riesgos de privacidad (PII): salidas cacheadas y capturas PNG en `sesion3/selenium-dryscrape` con datos reales de personas extraviadas, `Timestamp` en `sesion1/Encuesta.xlsx`, y archivos huérfanos municipales en `sesion2/` (`PAGOS_ENERO_2017.xlsx`, `Formato_27_Art._70_contratos_Enero_2017.xlsx`).

Este ADR registra las 8 decisiones arquitectónicas y editoriales acordadas para llevar `Version01` desde `master (a52d8ec)` al estándar ejecutable 2026 en `modernizacion-2026` (incluyendo las correcciones de auditoría en [`CORRECCIONES.md`](CORRECCIONES.md)).

---

## 2. Decisiones tomadas

### Decisión 1 — Entorno único `ds-312` en Python 3.12 (`conda-forge`) con versiones fijadas
- **Decisión:** Estandarizar todo `Version01` en el entorno mamba `ds-312` (`python=3.12.16`, `pandas=3.1.1`, `numpy=2.5.5`, `scikit-learn=1.9.1`, `scipy=1.18.1`, `matplotlib=3.11.2`, `seaborn=0.13.2`, `plotly=7.2.0`, `sqlalchemy=2.1.9`, `pyarrow=26.0.1`), añadiendo mediante aprobación explícita la Opción 2 (`ruff=0.17.7`, `nltk=3.10.4`, `lxml=6.2.1`, `xlrd=2.0.2`, `pytables=3.11.1`, `flask=3.1.3`, `pymongo=4.20.3`, `selenium=4.55.0`) más `beautifulsoup4=4.15.0` y `nbformat=5.11.1`, fijando las **33 dependencias** a la versión exacta instalada en `ds-312` dentro de [`environment.yml`](environment.yml).
- **Alternativas descartadas:**
  - Crear entornos separados por sesión o mantener kernels Python 2.7 / 3.4 / 3.14 heterogéneos (rompe portabilidad y mantenimiento).
  - Instalar solo el mínimo (`ruff`, `nltk`, `lxml`) o dejar las dependencias sin versión fijada.
- **Consecuencias:** Todos los 28 notebooks comparten un único kernel (`ds-312`) reproducible desde `environment.yml`, cubriendo los 16 imports de terceros detectados en el código (fuera de `sesion3/django`).

### Decisión 2 — Sustitución de TensorFlow 0.x/1.x y `tflearn` por `scikit-learn` (`MLP`)
- **Decisión:** No instalar `tensorflow` ni `tflearn` (abandonada) en `ds-312`, y reescribir `sesion6/Neural-Networks-with-TensorFlow.ipynb` usando **`scikit-learn`** (`MLPRegressor`, `MLPClassifier`, `Pipeline` + `StandardScaler`) sobre `sklearn.datasets.load_digits()` (offline) y funciones interactivas con `ipywidgets`, documentando la sustitución dentro del propio notebook.
- **Motivo técnico:** La máquina objetivo es macOS Intel (`x86_64`) con Python 3.12 y NumPy `2.5.5`; TensorFlow dejó de publicar wheels oficiales para macOS `x86_64` y presenta incompatibilidades con NumPy 2.x. Además, `tflearn` está abandonada y la celda 63 original tenía errores de forma (`[None, 2914, 2914, 1]`) y número de clases (`10` vs `8`).
- **Alternativas descartadas:** Instalar `tensorflow` o `pytorch` en un entorno separado de Deep Learning, o mantener código muerto de TF 0.x/1.x.
- **Consecuencias:** Cero conflictos binarios en `ds-312`; ejecución 100 % offline y determinista (`0.9756` de exactitud en `load_digits` con `alpha=0.01`, `random_state=42`).

### Decisión 3 — Reemplazo de librerías abandonadas y servicios externos caídos
- **Decisión:** Sustituir toda librería abandonada o servicio muerto por equivalentes vigentes reproducibles en `ds-312`, protegiendo cualquier celda opcional con red/servicios externos mediante `try/except`:
  - `dryscrape` + portal de extraviados → **Selenium 4** (`By.*`, `WebDriverWait`) + `BeautifulSoup` sobre HTML sintético local (`pagina_ejemplo.html`), unificando `Dryscrape.ipynb` y `Untitled.ipynb` en `WebScraping_Dinamico_Selenium.ipynb`.
  - Heroku (`HTTP/2 404`) → función léxica local `analizar_sentimiento()` en `sesion3/flask/app.py`, consumida en memoria con `app.test_client()` en `sesion3/01_Cliente_API_Sentimiento.ipynb`.
  - `camplight`/Campfire y URLs HTTP de 2013 en `sesion3/NLTK/NLP.ipynb` → eliminados; corpus pre-descargados en `~/nltk_data`.
  - `datasciencetoolkit.org` (`HTTP 403`) en `sesion4` → normalización y diccionario offline `NYC_SAMPLE_COORDS`.
  - `folium` (`.create_map()` eliminado) en `sesion4` → `plotly.express.scatter_map` (sin generar `osm.html` en el repo).
  - `geometryIO` / `osgeo` en `sesion4` → conversión analítica en `numpy` (`EPSG:2263 -> WGS84`) + proyección métrica local equirectangular + `scipy.spatial.KDTree` (`r = 100.0` m).
  - `PyMongo.ipynb` en `sesion3` → cola documental reproducible en `sqlite3.connect(":memory:")` con JSON + bloque opcional `pymongo.MongoClient(..., serverSelectionTimeoutMS=1500)`.
  - `distutils` (eliminado en Python 3.12, PEP 632) en `sesion1/intro/1. Sesión-3.ipynb` → `pyproject.toml` + `setuptools` + `pip install -e .`.
  - `bokeh` / `six` en `sesion2` → `plotly.express` / `io.StringIO`.
- **Alternativas descartadas:** Dejar celdas rotas documentadas como "solo lectura" o depender de servicios Docker/MongoDB/Heroku externos para pasar las pruebas.
- **Consecuencias:** Los 28 notebooks se ejecutan de inicio a fin sin errores tanto con red como en modo offline.

### Decisión 4 — Política estricta de privacidad (PII) y notebooks guardados sin salidas
- **Decisión:**
  1. Guardar todos los `.ipynb` del repositorio con `outputs = []` y `execution_count = None` (verificando la ejecución real fuera del repo en `/tmp/verif_version01/`).
  2. Eliminar las 6 capturas `sesion3/selenium-dryscrape/output_dryscrape_*.png` y limpiar salidas con datos personales reales de personas extraviadas.
  3. Retirar los datasets huérfanos con potencial PII municipal/contractual (`sesion2/PAGOS_ENERO_2017.xlsx`, `sesion2/Formato_27_Art._70_contratos_Enero_2017.xlsx`) y `sesion4/datasets/NYC-311-ServiceRequests.h5` (huérfano incompatible con `pd.read_hdf` en pandas 3.1 por formato Python 2).
  4. Anonimizar `sesion1/Encuesta.xlsx` eliminando la columna `Timestamp` y añadiendo `id_respuesta` (`1..43`), y modificar `1. Sesión-4 Práctica Encuesta.ipynb` para mostrar únicamente agregados/gráficas sin imprimir respuestas individuales crudas.
  5. Neutralizar nombres propios y eliminar rutas personales (`/home/joe/...`, `<HOME_USUARIO>/...`, `C:\Users\LJCR\...`) y textos políticos innecesarios en `sesion1/intro/1. Sesión-1.ipynb`.
- **Alternativas descartadas:** Conservar salidas cacheadas en el repo o mantener archivos `.xlsx` municipales huérfanos sin uso pedagógico.
- **Consecuencias:** Cero exposición de PII o rutas locales del autor/desarrollador en el historial futuro del repositorio.

### Decisión 5 — Unificación de duplicados, rescate del ZIP de `sesion2` y limpieza con `git mv`
- **Decisión:**
  1. **Rescate previo del ZIP de `sesion2` (~104.7 MB):** Extraer y fusionar los contenidos originales de los 8 notebooks dentro de `2.- Scientific Python Stack y Big Data Engineering.zip` (SciPy 1D/2D, `cKDTree`, `Spreadsheet-500000-rows.csv`, `veekun-pokedex.sqlite`, `data.xls`, `Regex`, e `img/`) con los notebooks en carpeta antes de eliminar el `.zip`.
  2. **Consolidación `sesion5` / `sesion6`:** Dejar `PythonRegression.ipynb` junto con los datasets canónicos `Cities.csv` y `Players.csv` en `sesion5/`, y consolidar `PythonClassification.ipynb` y `PythonClustering.ipynb` exclusivamente en `sesion6/` (leyendo `Path("../sesion5/Cities.csv")` y `Path("../sesion5/Players.csv")`), eliminando las copias duplicadas.
  3. **`train.csv` (Titanic, 891×12):** Mantener una copia normalizada por sesión (`sesion2/.../data/train.csv` y `sesion4/train.csv`) con fines de línea `LF` y SHA-256 idéntico (`4a437fde05fe5264e1701a7387ac6fb75393772ba38bb2c9c566405af5af4bd7`) para preservar la independencia de ambas sesiones.
  4. **Limpieza de duplicados, borradores y basura:** Eliminar 25 archivos en `.ipynb_checkpoints/`, 9 `.DS_Store`, 2 directorios vacíos (`dora-ladoctora`, `precios-del-dia`), `sesion3/flask/project_name/` (copia accidental de `django/project_name/`), `sesion2/.../FL_insurance_sample.csv` en raíz (conservando `data/FL_insurance_sample.csv`), `sesion0/mortalidad_materna_02-14.zip` y `.xlsx`, `sesion2/untitled.py`, `magic.csv`, `hola.csv`, `sesion2/Untitled.ipynb`, `workspace.ipynb`, `workspace2.ipynb`, y `sesion1/intro/1. Sesión-4-workspace.ipynb` (rescatando sus ejemplos útiles en `Sesión-1` y `Sesión-2`).
  5. **Renombres con `git mv`:** Renombrar `sesion1/Untitled.ipynb`, `sesion3/Untitled.ipynb`, `Dryscrape.ipynb`, `3 .- Sesion 3...` y mover `data.xls` y `train.csv` dentro de `sesion2/.../data/`.
  6. **Referencia histórica congelada:** Conservar `sesion3/django/project_name/` (`Django 1.10`) sin modificar como referencia histórica de estructura Django, documentada en [`sesion3/README.md`](sesion3/README.md).
- **Alternativas descartadas:** Borrar el ZIP de `sesion2` sin fusionar su contenido (habría perdido ~80 % del material de SciPy y SQL), o centralizar todos los CSV en una sola carpeta raíz `datos/` rompiendo la autonomía por sesión.
- **Consecuencias:** Repositorio reducido de 35 a 28 notebooks activos sin duplicados, más ligero (~105 MB menos del ZIP y eliminación de archivos vendor duplicados) y con historial rastreable mediante `git mv`.

### Decisión 6 — Datos faltantes, codificación UTF-8, reproducibilidad y calidad de código
- **Decisión:**
  - Recodificar `sesion0/mortalidad_materna_2002-2014.csv` de `latin-1` a `UTF-8`.
  - Sustituir `transcript.july` por [`sesion3/NLTK/data/transcript_sintetico.json`](sesion3/NLTK/data/transcript_sintetico.json) marcado explícitamente como **sintético** (`semilla: 42`).
  - Descargar y documentar con URL, licencia y SHA-256 en [`sesion6/data/FUENTES.md`](sesion6/data/FUENTES.md) `german_credit.csv` (UCI) y `pima_diabetes.csv` (OpenML v1 en reemplazo del enlace UCI `HTTP 404`), usando `load_wine()` y `load_breast_cancer()` de `sklearn.datasets`.
  - Imponer en todos los notebooks: `nbformat` 4.5 normalizado, `pathlib.Path` relativo, f-strings, semillas fijas (`42` / `1` donde correspondía en `StratifiedKFold` original), `Pipeline` de `scikit-learn` en flujos ML, eliminación de fugas de datos (`train_set[:350]`/`test_set[150:]` en `NLP.ipynb`; escalado dentro de `Pipeline`), corrección de bugs lógicos (filtro bisiesto feb 2012 de `476` → `478` clientes en `sesion4`; `np.split` en `Neural-Networks`), refactorización de `while True: raw_input(...)` a funciones no bloqueantes en `sesion5`, y cumplimiento estricto de `ruff check` (`0` errores).
- **Alternativas descartadas:** Dejar ejecuciones estocásticas sin semilla o depender de descargas externas en tiempo de clase sin respaldo.
- **Consecuencias:** Todos los resultados numéricos son deterministas y los cambios frente a `master` quedan explicados en cada notebook y en [`CHANGELOG.md`](CHANGELOG.md).

### Decisión 7 — Estructura pedagógica uniforme y preservación de autoría
- **Decisión:** Mantener el orden temático y créditos originales (Ricardo Alanís / HackerSchool Mty, Luciano M. Guasco, Gaël Varoquaux / Andreas Müller / Jaques Grobler, Jake VanderPlas), añadiendo en español las 5 secciones estándar en cada uno de los 28 notebooks: *Objetivos de la sesión*, *Tips*, *Conceptos básicos y complementarios*, *Glosario* y *Qué cambió respecto a la versión original*, además de `README.md` por sesión y general.
- **Alternativas descartadas:** Traducir o reordenar desde cero eliminando la estructura del curso original.

### Decisión 8 — Correcciones de auditoría post-modernización (`CORRECCIONES.md`, C1–C5)
- **Decisión:** Incorporar los ajustes de revisión externa registrados en [`CORRECCIONES.md`](CORRECCIONES.md) y verificados en [`informes/correcciones.md`](informes/correcciones.md):
  1. **C1 + C3 (`environment.yml`):** Incorporar `beautifulsoup4=4.15.0` y `nbformat=5.11.1` y fijar las 33 dependencias a las versiones exactas de `ds-312` sin actualizar paquetes.
  2. **C2 (rutas portables):** Sustituir todos los enlaces `file://...` locales en los 14 archivos Markdown por rutas relativas verificadas (`80/80` válidas) y eliminar cualquier referencia absoluta al directorio de usuario local en la documentación.
  3. **C4 (granularidad del profesor):** Recuperar desde `a52d8ec` la división en celdas, títulos y orden original en `sesion1/intro/1. Sesión-1.ipynb` (`109` celdas), `sesion1/intro/1. Sesión-3.ipynb` (`135` celdas) y `sesion3/NLTK/NLP.ipynb` (`91` celdas), conservando las correcciones Python 3.12, las 5 secciones pedagógicas, cero PII/salidas/rutas locales y trazabilidad completa celda por celda (`O[0]..O[N-1]`).
  4. **C5 (`ruff` global):** Documentar `# noqa: BLE001` en [`progreso.py`](progreso.py) para la captura amplia intencional al validar notebooks, logrando `ruff check . --extend-exclude sesion3/django` con `0` errores (`All checks passed!`).
  5. **Fuera de alcance registrado para decisión humana:** Limpieza de PII en el historial previo de `master`, CI con GitHub Actions y reubicación del andamiaje (`PROMPT_*`, `progreso.py`, `informes/`).
- **Alternativas descartadas:** Mantener los enlaces `file://` absolutos en los `README.md`, dejar sin fijar las versiones en `environment.yml`, o conservar celdas fusionadas en los 3 notebooks restaurados.
- **Consecuencias:** Entorno totalmente fijado y reproducible, documentación 100 % portable en cualquier clon del repositorio, fidelidad estructural verificada frente al curso original del profesor y `28/28` notebooks re-ejecutados sin errores en `/tmp/verif_correcciones/`.

---

## 3. Comparativa rápida: `master (a52d8ec)` vs `modernizacion-2026`

| Dimensión | `master` (`a52d8ec`) | `modernizacion-2026` |
|---|---|---|
| Notebooks activos | 35 (incluye duplicados y `Untitled`/`workspace`) | **28** únicos, nombrados y estructurados |
| Kernels | 7 en Python 2.7 + 28 entre 3.4, 3.5, 3.13, 3.14 | **28/28** en `ds-312` (Python `3.12.16`) |
| Formato `nbformat` | 4.0 y 4.5 con `MissingIDFieldWarning` | **4.5 normalizado** (`0` warnings) |
| Ejecución completa (`nbconvert`) | Múltiples fallos bloqueantes (Py2, `.ix`, `'rU'`, 404, 403, `dryscrape`, `tflearn`) | **28/28 exitosos** (`exit 0` en `/tmp/verif_correcciones/`) |
| Calidad estática (`ruff check`) | No instalado / múltiples `SyntaxError` e imports rotos | **0 errores** (`All checks passed!` en todo el repo excluyendo `sesion3/django`) |
| Entorno y enlaces | Sin `environment.yml` / rutas personales locales | **33 deps fijadas** en `environment.yml` + **80/80** enlaces relativos portables |
| PII y basura en repo | Capturas con PII real, `Timestamp` en encuesta, 25 checkpoints, 9 `.DS_Store`, ZIP 104.7 MB | **0 PII en salidas/PNGs**, `Encuesta.xlsx` anonimizada, `0` checkpoints/`.DS_Store` |
| Documentación | Solo `README.md` de 8 líneas | `README.md` general + 7 `README.md` por sesión + `DIAGNOSTICO.md` + `CHANGELOG.md` + `ADR-001` + `CORRECCIONES.md` |

---

## 4. Referencias

- [`DIAGNOSTICO.md`](DIAGNOSTICO.md) — Evidencia literal celda por celda de Fases 0 y 1.
- [`CHANGELOG.md`](CHANGELOG.md) — Inventario detallado de cambios, sustituciones y celdas opcionales con red.
- [`CORRECCIONES.md`](CORRECCIONES.md) y [`informes/correcciones.md`](informes/correcciones.md) — Criterios C1–C5, evidencias verificadas y trazabilidad celda por celda de C4.
- [`environment.yml`](environment.yml) — Definición reproducible del entorno `ds-312` con versiones fijadas.
- [`README.md`](README.md) — Guía general de uso y verificación del curso.

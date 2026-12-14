# CHANGELOG — Modernización `Datajupyer/Version01` (2026)

Modernización de las sesiones `sesion0`–`sesion6` al estándar **Python 3.12 (`ds-312`)**, `nbformat` 4.5, `pathlib.Path`, `ruff`, semillas reproducibles y `Pipeline` de `scikit-learn`. Los **28 notebooks activos** conservan la autoría y estructura pedagógica original e incorporan 5 secciones en español (*Objetivos de la sesión*, *Tips*, *Conceptos básicos y complementarios*, *Glosario* y *Qué cambió respecto a la versión original*).

---

## 1. Entorno y dependencias (`environment.yml`)

- Exportado y actualizado [`environment.yml`](environment.yml) con 31 dependencias explícitas de `ds-312` (`conda-forge`, Python `3.12.16`, `pandas 3.1.1`, `numpy 2.5.5`, `scikit-learn 1.9.1`, `scipy 1.18.1`, `matplotlib 3.11.2`, `seaborn 0.13.2`, `sqlalchemy 2.1.9`, `plotly 7.2.0`, `pyarrow 26.0.1`).
- Instalados en `ds-312` tras aprobación: `ruff 0.17.7`, `nltk 3.10.4`, `lxml 6.2.1`, `xlrd 2.0.2`, `pytables 3.11.1`, `flask 3.1.3`, `pymongo 4.20.3`, `selenium 4.55.0`.
- Descargados en `~/nltk_data`: `punkt`, `punkt_tab`, `averaged_perceptron_tagger_eng`, `wordnet`, `omw-1.4`, `maxent_ne_chunker_tab`, `words`, `stopwords`, `gutenberg`, `movie_reviews`, `brown`.

---

## 2. Eliminaciones, movimientos (`git mv`) y limpieza de PII

### Eliminaciones aprobadas
- **Basura técnica:** 25 archivos en `.ipynb_checkpoints/`, 9 `.DS_Store`, `sesion2/untitled.py` (0 bytes), 2 directorios vacíos no rastreados (`sesion3/DatabaseConnectors/dora-ladoctora`, `sesion3/scrapy/precios-del-dia`). `.gitignore` actualizado.
- **Duplicados exactos y archivos reemplazados:**
  - `sesion0/mortalidad_materna_02-14.zip` y `sesion0/mortalidad_materna_2002-2014.xlsx` (duplicado/variante de `mortalidad_materna_2002-2014.csv`).
  - `sesion1/intro/1. Sesión-4-workspace.ipynb` (ejemplos útiles rescatados en `Sesión-1` y `Sesión-2`).
  - `sesion2/2.- Scientific Python Stack y Big Data Engineering.zip` (104.7 MB; contenido original de sus 8 notebooks fusionado previamente en los notebooks de la carpeta).
  - `sesion2/Untitled.ipynb`, `sesion2/magic.csv`, `sesion2/.../workspace.ipynb`, `sesion2/.../workspace2.ipynb`, `sesion2/.../hola.csv`, `sesion2/.../FL_insurance_sample.csv` (se conserva `data/FL_insurance_sample.csv`).
  - `sesion3/flask/project_name/` (copia duplicada de `sesion3/django/project_name/`).
  - `sesion3/selenium-dryscrape/Untitled.ipynb` y los 6 `output_dryscrape_*.png` (contenían **PII real** de personas extraviadas).
  - `sesion4/osm.html` y `sesion4/datasets/NYC-311-ServiceRequests.h5` (huérfano incompatible con `pd.read_hdf` en pandas 3.1).
  - `sesion5/PythonClassification.ipynb` y `sesion5/PythonClustering.ipynb` (duplicados exactos de `sesion6/`).
  - `sesion6/Cities.csv` y `sesion6/Players.csv` (unificados canónicamente en `sesion5/`).
- **Huérfanos con potencial PII retirados:** `sesion2/PAGOS_ENERO_2017.xlsx`, `sesion2/Formato_27_Art._70_contratos_Enero_2017.xlsx`.

### Movimientos y renombres (`git mv`)
- `sesion1/Untitled.ipynb` → `sesion1/1. Sesión-4 Práctica Encuesta.ipynb`
- `sesion2/.../data.xls` → `sesion2/.../data/data.xls`
- `sesion2/.../train.csv` → `sesion2/.../data/train.csv` (normalizado CRLF → LF, SHA-256 idéntico a `sesion4/train.csv`)
- `sesion3/Untitled.ipynb` → `sesion3/01_Cliente_API_Sentimiento.ipynb`
- `sesion3/selenium-dryscrape/Dryscrape.ipynb` → `sesion3/selenium-dryscrape/WebScraping_Dinamico_Selenium.ipynb`
- `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` → `sesion4/3.- Sesión 3 Práctica de Análisis exploratorio.ipynb`

### Anonimización y normalización de datos
- `sesion0/mortalidad_materna_2002-2014.csv`: recodificado de `latin-1` a `UTF-8` (`15,330 × 58`).
- `sesion1/Encuesta.xlsx`: eliminada la columna `Timestamp` y agregada `id_respuesta` (`1..43`) en la hoja `Form Responses 1` (`43 × 8`).
- Limpiadas todas las salidas guardadas (`outputs = []`) de los 28 notebooks para eliminar caché con PII, rutas absolutas locales (`<HOME_MACOS>/...`, `/home/...`) y errores heredados.

---

## 3. Datos sintéticos o reemplazados (`sesion3` y `sesion6`)

- **Sintético (`sesion3/NLTK/data/transcript_sintetico.json`):** generado con `random.seed(42)` (60 mensajes) para sustituir `transcript.july` faltante en `NLP.ipynb`, marcado explícitamente como `sintetico: true`.
- **Sintético (`sesion3/selenium-dryscrape/pagina_ejemplo.html`):** catálogo HTML/JS local sin PII para reemplazar el portal externo en `WebScraping_Dinamico_Selenium.ipynb`.
- **Datasets verificados en `sesion6/data/` (documentados en [`sesion6/data/FUENTES.md`](sesion6/data/FUENTES.md)):**
  - `german_credit.csv` (1,000 × 25, UCI ML Repository `german.data-numeric`).
  - `pima_diabetes.csv` (768 × 9, OpenML dataset `diabetes` v1 en sustitución del enlace UCI 404).
  - Wine y Breast Cancer cargados directamente desde `sklearn.datasets` (`load_wine()`, `load_breast_cancer()`).

---

## 4. Correcciones y sustituciones por sesión (resumen)

- **`sesion1` (4 notebooks + `mipaquete/` + `nssample/`):**
  - Migradas 5 celdas CLI a Markdown (`mamba`/`conda`), acotado bucle infinito `while True:`, envueltas excepciones didácticas (`TypeError`, `StopIteration`, `ValueError`), corregido `IndentationError` y `AttributeError` en `MiClase.cls_list`, reemplazado `distutils` (eliminado en 3.12) por `pyproject.toml`/`setuptools`, `!tree` por `pathlib.Path`, `random.seed(42)`, `comments` neutros y gráficas agregadas sin exponer respuestas crudas de `Encuesta.xlsx`.
- **`sesion2` (9 notebooks):**
  - Fusionado el contenido pedagógico original del ZIP (SciPy 1D/2D `CubicSpline`/`RectBivariateSpline`, `cKDTree`, vectorización NumPy vs Python, `veekun-pokedex.sqlite`, `Spreadsheet-500000-rows.csv` `ISO-8859-1`, `data.xls` con `xlrd`, `re.compile`, e imágenes en `img/`).
  - Corregido `pd.DataFrame.from_csv` → `pd.read_csv`, `.corr(numeric_only=True)`, `%%cmd`/CLI a Markdown, `bokeh` → `plotly.express`, `six` → `io.StringIO`, `Pipeline` + `ColumnTransformer` en `Reto Kaggle.ipynb` (`Accuracy CV 0.8146`, `ROC-AUC 0.8639`).
- **`sesion3` (5 notebooks + `flask/app.py`):**
  - `flask/app.py` y `01_Cliente_API_Sentimiento.ipynb`: reemplazada la URL caída de Heroku (`HTTP 404`) por análisis de sentimiento léxico local consumido vía `app.test_client()`.
  - `PyMongo.ipynb`: cola documental reproducible en `sqlite3` en memoria + `BeautifulSoup(..., "html.parser")` + bloque opcional para MongoDB.
  - `NLP.ipynb`: eliminados `camplight`/Campfire e `imgs/` faltantes; corregidos `.definition()`, `freq_dist[word] += 1`, `//`, `most_common(1500)`, fuga train/test (`[:350]` / `[350:]`) y `random.seed(42)`.
  - `Chapter 2 - Introduction to Scikit-learn.ipynb`: migrados `sklearn.model_selection`, `sklearn.discriminant_analysis`, `Pipeline` y `random_state=42`.
  - `WebScraping_Dinamico_Selenium.ipynb`: sustituida `dryscrape` (abandonada) por Selenium 4 (`By.*`, `WebDriverWait`) sobre `pagina_ejemplo.html`.
- **`sesion4` (3 notebooks):**
  - Migrado kernel Python 2.7 → `ds-312`; `normed=True` → `density=True`; `numeric_only=True` en `.mean()`, `.cov()`, `.corr()`, `.sum()`; semillas `np.random.default_rng(42)`; quitados CDN Bootstrap 3.3.6; reordenado `del data["Name"]`; corregido `df.Pclass` → `data.Pclass`; corregido filtro bisiesto feb 2012 (`478` clientes vs `476`); completadas las 11 preguntas de `SampleBusiness`; sustituidos `datasciencetoolkit.org` (403) por diccionario local NYC, `folium` por `plotly.express.scatter_map` y `geometryIO`/`osgeo` por conversión analítica `EPSG:2263 -> WGS84` + `KDTree` en metros; corregidos `.ix` y typo `ubwayXYValues`.
- **`sesion5` (1 notebook):**
  - `PythonRegression.ipynb`: kernel Python 2.7 → `ds-312`, `open(..., 'rU')` → `pd.read_csv(Path(...))`, `raw_input` → función `predecir_temperatura(...)` no bloqueante, `float(Series)` → `.iloc[0]`, añadida sección `Pipeline` + `LinearRegression` (`R² = 0.5981`, `MAE = 1.4137 °C`) y resueltos los 4 ejercicios de `Players.csv` (regresión simple y múltiple `R² = 0.6843`).
- **`sesion6` (6 notebooks):**
  - Kernels Python 2.7 → `ds-312`; eliminadas `.ix`, `open(..., 'rU')`, `sklearn.cross_validation`, `samples_generator`, `IPython.html.widgets`, `scipy.misc.comb`, `non_negative=True`, `base_estimator=`, `get_feature_names()` y `stop_words=set(...)`.
  - `PythonClassification.ipynb`: `train_test_split` estratificado + `Pipeline` + semillas fijas en lugar de cortes secuenciales sin semilla.
  - `PythonClustering.ipynb`: `Pipeline(StandardScaler(), KMeans(..., random_state=42))` y ejes documentados.
  - `Chapter 2` Naive Bayes: `remove=('headers', 'footers', 'quotes')` por privacidad y realismo (test accuracy `0.7615`).
  - `Neural-Networks-with-TensorFlow.ipynb`: sustituida la librería abandonada `tflearn` y TensorFlow 0.x/1.x por `scikit-learn` (`MLPRegressor`, `MLPClassifier` con `Pipeline` + `StandardScaler` sobre `load_digits()`, test accuracy `0.9756`), eliminando enlaces rotos de Droplr.

---

## 5. Celdas opcionales con red o servicios externos y pendientes

Todas las celdas siguientes están protegidas con manejo de excepciones / fallbacks offline para que la ejecución completa del curso no falle sin red o daemons locales:

| Notebook | Celda / Bloque | Dependencia externa | Comportamiento offline |
|---|---|---|---|
| `sesion2/.../Fuentes de datos.ipynb` | Celda 10 | API Banco Mundial (`api.worldbank.org`) | Captura error/timeout y usa respaldo sintético |
| `sesion3/01_Cliente_API_Sentimiento.ipynb` | Celda 9 | Servidor HTTP Flask local (`127.0.0.1:5000`) | Captura `requests.RequestException`; el notebook ya prueba la API en memoria con `app.test_client()` |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | Celda 11 | Daemon MongoDB (`localhost:27017`) | Captura `PyMongoError`; la práctica principal ejecuta sobre `sqlite3` en memoria |
| `sesion3/selenium-dryscrape/WebScraping_Dinamico_Selenium.ipynb` | Celda 5 | Navegador Chrome / ChromeDriver *headless* | Captura `WebDriverException` (verificado OK en entorno actual con Chrome disponible) |
| `sesion3/NLTK/NLP.ipynb` | Celda 4 | `nltk.download(...)` (comentada) | Usa corpus pre-descargados en `~/nltk_data` |
| `sesion4/3.- Sesión 1` y `Sesión 2` | Celdas Markdown | Imágenes remotas HTTP en Markdown | Solo referencia visual; no bloquean ejecución del kernel |
| `sesion4/3.- Sesión 3...` | Mapa `plotly` | Tiles OSM al abrir el mapa en navegador | No bloquea ejecución del kernel |
| `sesion6/Chapter 2...Naive Bayes.ipynb` | Celda 6 | `fetch_20newsgroups` (~14 MB la primera vez) | Protegida con `try/except`; usa corpus sintético reproducible si no hay red |

### Pendiente / Fuera de alcance
- **`sesion3/django/project_name/`:** conservado intacto como referencia histórica de `Django 1.10` (`requirements.txt` EOL de 2016, excluido de `ruff check` y ejecución). **PENDIENTE** solo si en el futuro se decide migrarlo a Django 5+ o retirarlo del temario.
- **`sesion0/mortalidad_materna_2002-2014.csv`:** validado en UTF-8 (`15,330 × 58`), sin notebook propio asignado en `sesion0/`.
- **Nota de verificación (`ruff` y `nbconvert`):** los 28 notebooks activos pasan `nbformat.validate` (0 warnings), `ruff check` (0 errores) y `jupyter nbconvert --execute` con kernel `ds-312` (28/28 exitosos en `/tmp/verif_version01/`).

# Diagnóstico Técnico — `sesion3/` (Fase 1, Solo Lectura)

- **Repositorio:** `Datajupyer/Version01`
- **Entorno de referencia:** `ds-312` (Python 3.12.16, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, matplotlib 3.11.2, seaborn 0.13.2, beautifulsoup4 4.15.0, requests 2.34.2, nbformat 5.11.1)
- **Alcance:** Inspección en solo lectura de `sesion3/` (436 archivos rastreados en Git, `11,362,583` bytes totales, más 2 directorios vacíos no rastreados).

---

## 1. Resumen de Inventario

### 1.1 Conteo global y verificación en Git
- **Archivos rastreados (`git ls-files --stage sesion3 | wc -l`):** `436` archivos (`11,362,583` bytes).
- **Submódulos / gitlinks (`160000`):** Ninguno (`git ls-files --stage sesion3 | grep '^160000'` sin resultados; no existe `.gitmodules`).
- **Directorios vacíos no rastreados (verificados con `ls -la`, `git ls-files --stage`, `git status --ignored -s`):**
  - `sesion3/DatabaseConnectors/dora-ladoctora` (`total 0`, solo `.` y `..`, no rastreado ni ignorado; probable remanente de un clon Git anidado sin contenido).
  - `sesion3/scrapy/precios-del-dia` (`total 0`, solo `.` y `..`, no rastreado ni ignorado; probable remanente de un clon Git anidado sin contenido).
- **Basura / artefactos de entorno:**
  - `3` archivos `.DS_Store`: `sesion3/.DS_Store` (`8,196` bytes), `sesion3/DatabaseConnectors/.DS_Store` (`6,148` bytes), `sesion3/scrapy/.DS_Store` (`6,148` bytes).
  - `8` archivos en `.ipynb_checkpoints/` (incluyendo un checkpoint huérfano `SQLAlchemy-checkpoint.ipynb` sin notebook fuente en `sesion3/DatabaseConnectors/`).

### 1.2 Notebooks principales (6 archivos)

| Ruta relativa | Tamaño (bytes) | SHA-256 | Celdas | `nbformat.validate` | `kernelspec` / `language_info.version` |
|---|---:|---|---:|---|---|
| `sesion3/Untitled.ipynb` | 2,157 | `dfe2ea80d61a74567da4d66bda94ce725e8ef761b6268b57beaab7c296ac2635` | 6 | VALID (`4.0`) | `python3` (`Python 3`) / `3.4.1` |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | 5,660 | `427371b7b09cd685c966eca605dc2d401fed7bff233b82da19278df8d6a40017` | 9 | VALID (`4.0`) | `python3` (`Python 3`) / `3.4.1` |
| `sesion3/NLTK/NLP.ipynb` | 1,491,346 | `aef4e3eba164d216cf510804ec183d244b5218ab6d9ffb7704bccae45aab9835` | 136 | VALID (`4.0`) | `python3` (`Python 3`) / `3.4.1` |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | 637,540 | `303dbe065f3bb769b9849ccfdbcadad6b4cebe153fcf0262c3c62de424d69043` | 38 | VALID (`4.0`) | `python3` (`Python 3`) / `3.4.1` |
| `sesion3/selenium-dryscrape/Dryscrape.ipynb` | 39,612 | `0994748e4906b2282ccc7acfd75c8f139149f6a4c923b7f291ce9666b9c20855` | 23 | VALID (`4.0`) | `python3` (`Python 3`) / `3.4.1` |
| `sesion3/selenium-dryscrape/Untitled.ipynb` | 2,786 | `8d72bfe9ae68d88ac2e5362561649fc909ed634896fd63aa6af0dc8dff717085` | 12 | VALID (`4.0`) | `python3` (`Python 3`) / `3.4.1` |

### 1.3 Checkpoints detectados (8 archivos en `.ipynb_checkpoints/`)

| Ruta relativa | Tamaño (bytes) | SHA-256 | Celdas | Observación |
|---|---:|---|---:|---|
| `sesion3/.ipynb_checkpoints/Dryscrape-checkpoint.ipynb` | 74,283 | `6b1ee79a5323150e1e00b8cc32e7a40455c403c0575ad293fbf432c76dc7b70e` | 9 | Versión previa en raíz de `sesion3/` |
| `sesion3/.ipynb_checkpoints/Untitled-checkpoint.ipynb` | 72 | `d89d8f240bf69ad84858bd205df7c4c4e46df0f2e4f726420014db71baa22540` | 0 | Vacío (`kernelspec: None`) |
| `sesion3/DatabaseConnectors/.ipynb_checkpoints/PyMongo-checkpoint.ipynb` | 72 | `d89d8f240bf69ad84858bd205df7c4c4e46df0f2e4f726420014db71baa22540` | 0 | Vacío (`kernelspec: None`) |
| `sesion3/DatabaseConnectors/.ipynb_checkpoints/SQLAlchemy-checkpoint.ipynb` | 72 | `d89d8f240bf69ad84858bd205df7c4c4e46df0f2e4f726420014db71baa22540` | 0 | Huérfano: no existe `SQLAlchemy.ipynb` |
| `sesion3/NLTK/.ipynb_checkpoints/NLP-checkpoint.ipynb` | 1,491,346 | `aef4e3eba164d216cf510804ec183d244b5218ab6d9ffb7704bccae45aab9835` | 136 | Idéntico SHA-256 a `NLP.ipynb` |
| `sesion3/scikit-learn/.ipynb_checkpoints/Chapter 2 - Introduction to Scikit-learn-checkpoint.ipynb` | 629,987 | `d6ce97cf4148fd4064cb3f19411dfb3130695781aadc875487266fc86ec6d46a` | 32 | Borrador previo (32 vs 38 celdas) |
| `sesion3/selenium-dryscrape/.ipynb_checkpoints/Dryscrape-checkpoint.ipynb` | 74,461 | `bed9681dc2e400a727ee9ca623b82b02d4dbd6ff69d63ccc1628c1f1c3504e77` | 10 | Borrador previo (10 vs 23 celdas) |
| `sesion3/selenium-dryscrape/.ipynb_checkpoints/Untitled-checkpoint.ipynb` | 2,225 | `355155de1ef30280a9901daa2847c4985b8fb6b6347659576b7e02196a39edfb` | 9 | Borrador previo (9 vs 12 celdas) |

### 1.4 Scripts, imágenes y proyectos web (`flask/` y `django/`)

| Ruta relativa | Tamaño (bytes) | SHA-256 / Resumen | Descripción |
|---|---:|---|---|
| `sesion3/flask/app.py` | 390 | `cb0f8dcfd9227461b3407066ef60f325dc5bd3826f3603befb1d7a4c8ac670ca` | Micro-API Flask (15 líneas) que consume la app Heroku de análisis de sentimiento |
| `sesion3/selenium-dryscrape/output_dryscrape_1.png` | 271,703 | `792a1ff983bd120a96d5fa6066022d1bab65ab6dbd46abbb23ea65f2ccf6b9d9` | Captura PNG (`1024x1024px`); SHA-256 idéntico a `output_dryscrape_5.png` |
| `sesion3/selenium-dryscrape/output_dryscrape_2.png` | 357,927 | `7a687ce511e328f2f197b0b0a6ac9c3bf603c2669bb8e6063100da68d2434596` | Captura PNG (`1024x1024px`) tras `q.form().submit()` |
| `sesion3/selenium-dryscrape/output_dryscrape_4.png` | 358,156 | `1b138f62e2e08b575b8abd8ced5cab1aefb0ccbaf270a3f8f42521d87edda473` | Captura PNG (`1024x1024px`) en celda 13 |
| `sesion3/selenium-dryscrape/output_dryscrape_5.png` | 271,703 | `792a1ff983bd120a96d5fa6066022d1bab65ab6dbd46abbb23ea65f2ccf6b9d9` | Captura PNG (`1024x1024px`); duplicado exacto de `output_dryscrape_1.png` |
| `sesion3/selenium-dryscrape/output_dryscrape_click.png` | 271,758 | `5ee53c07b056a680c5904358f4e64767f4d57a51c7239c9fa18346bc36447a48` | Captura PNG (`1024x1024px`) tras click en botón `siguiente` |
| `sesion3/selenium-dryscrape/output_dryscrape_gutierrez.png` | 272,699 | `317ef9102d3d1828d6f3787e1619fd19e013090a56342d11916462fa384c39c4` | Captura PNG (`1024x1024px`) con término de búsqueda ingresado |
| `sesion3/django/project_name/` (sin `static/`) | ~32,571 | 37 archivos (código/config/templates) | Plantilla `django-starter-template` (`fasouto`) sin instanciar (`Django==1.10`, Python `2.7`/`3.4`) |
| `sesion3/django/project_name/project_name/static/` | 2,504,093 | 170 archivos (`css/`, `img/`, `js/`, `less/`, `vendor/bootstrap/`) | Assets estáticos y fuentes/LESS/JS vendor de Bootstrap 3 |
| `sesion3/flask/project_name/` (sin `static/`) | ~32,571 | 37 archivos | **Copia byte-a-byte idéntica** a `sesion3/django/project_name/` (`diff -r -q` = código 0) |
| `sesion3/flask/project_name/project_name/static/` | 2,504,093 | 170 archivos (`css/`, `img/`, `js/`, `less/`, `vendor/bootstrap/`) | **Copia byte-a-byte idéntica** al `static/` de `sesion3/django/project_name/` |
| `sesion3/.DS_Store`, `DatabaseConnectors/.DS_Store`, `scrapy/.DS_Store` | 20,492 | `487768...`, `d65165...`, `9bf9de...` | Metadatos de Finder macOS rastreados en Git |

**Nota sobre `sesion3/django/project_name` y `sesion3/flask/project_name`:**
- Ambos contienen exactamente la misma plantilla `fasouto/django-starter-template` (verificado con `diff -r -q sesion3/django/project_name sesion3/flask/project_name`, salida vacía y código `0`).
- No es un proyecto Flask ni una app Django personalizada: es la plantilla cruda para `Django==1.10` (compatible con `py27,py34` en `tox.ini` y `PYTHON_BIN = "python3.4"` en `fabfile.py`), con `manage.py` apuntando a `project_name.settings.development` (`SECRET_KEY = "secret"`), `requirements.txt` de 2016 (`Fabric==1.12.0`, `pycrypto==2.6.1`, `psycopg2==2.6.2`) y una app `apps/base` mínima que solo renderiza `base/home.html`. Su presencia dentro de `sesion3/flask/project_name` es claramente una copia accidental de la plantilla de Django.

---

## 2. Tabla de Hallazgos

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion3/Untitled.ipynb` | metadata | `language_info.version: '3.4.1'` y nombre de archivo `sesion3/Untitled.ipynb` sin títulos ni objetivos en Markdown | REESCRIBIR | Renombrar (ej. `01_Cliente_API_Sentimiento.ipynb`), actualizar metadata a Python 3.12 y agregar portada, objetivos, manejo de errores HTTP y alternativa local sin depender de Heroku | alta |
| `sesion3/Untitled.ipynb` | celda 1 | `data = requests.get("https://damp-spire-78293.herokuapp.com/sentiment?text=Los%20alumnos%20de%20la%20case%20de%20ciencia%20de%20datos%20son%20bien%20chidos")` | CORREGIR | La URL responde `HTTP/2 404` (`curl -sS -I --max-time 5` contra `heroku-router`). Sustituir por un servicio local reproducido en clase (p. ej. FastAPI/Flask o función local de análisis de sentimiento) y agregar `timeout=` + `raise_for_status()` | alta |
| `sesion3/Untitled.ipynb` | celda 3 | `data = requests.get("https://damp-spire-78293.herokuapp.com/sentiment?text="+text)` | CORREGIR | Evitar concatenación manual de query string (usar `params={"text": text}`), validar código HTTP y manejar error de conexión / 404 | alta |
| `sesion3/Untitled.ipynb` | celda 5 | `''` (celda de código vacía al final del notebook) | ELIMINAR | Eliminar celda vacía residual | alta |
| `sesion3/flask/app.py` | líneas 5-13 | `data = requests.get("https://damp-spire-78293.herokuapp.com/sentiment?text="+text)` y `text = str(request.args.get('text'))` | ACTUALIZAR | `flask` no está en `ds-312` y el backend Heroku devuelve `HTTP/2 404`; si se conserva como demo web, reemplazar endpoint muerto por modelo/regla local, usar `request.args.get('text', '')` y `params={'text': text}` con `timeout` | alta |
| `sesion3/flask/project_name` | archivo | `diff -r -q sesion3/django/project_name sesion3/flask/project_name` -> salida vacía (`IDENTICAL_EXIT_0`, 207 archivos, 2,536,664 bytes) | ELIMINAR | Copia exacta e involuntaria de la plantilla de Django (`django-starter-template`) dentro de `flask/`. Proponer eliminar `sesion3/flask/project_name` para evitar duplicación y confusión | alta |
| `sesion3/django/project_name/readme.md` | archivo | `An easy to use project template for Django 1.10... Compatible with python 2.7 and 3.4` | ACTUALIZAR | Conservar únicamente como referencia histórica de estructura Django o documentar en un `README.md` de `sesion3/` que es una plantilla `Django 1.10` / Python 3.4 sin instanciar (no ejecutable en `ds-312`) | alta |
| `sesion3/django/project_name/requirements.txt` | archivo | `Django==1.10`, `Fabric==1.12.0`, `pycrypto==2.6.1`, `psycopg2==2.6.2` | ACTUALIZAR | Dependencias de 2016 incompatibles con Python 3.12 (`pycrypto` abandonado/inseguro, `Fabric 1.x` solo Python 2, `Django 1.10` EOL). Documentar como referencia histórica o actualizar stack si se decide mantener vivo | alta |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | metadata | `language_info.version: '3.4.1'`, sin celdas Markdown introductorias ni objetivos | REESCRIBIR | Agregar contexto pedagógico, guía de levantamiento de MongoDB (p. ej. Docker local + script semilla) o alternativa reproducible sin servidor externo previo | alta |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | celda 0 | `from pymongo import MongoClient` / `client = MongoClient()` / `db = client.db.queue` | CORREGIR | `pymongo` no está instalado en `ds-312` (`ModuleNotFoundError`) y `MongoClient()` exige instancia local de MongoDB en `localhost:27017` con la colección `db.queue` ya poblada (2,620–2,680 docs) | alta |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | celda 6 | `transaction_page = "http://compras.imss.gob.mx/?P=imsscomprofich&f="+ str(transaction_number)`, `soup = BeautifulSoup(content.content)`, `soup.findAll("span", {"class":"txtdesccaja"})` | CORREGIR | Especificar parser `BeautifulSoup(content.content, "html.parser")` (evita `UserWarning` y dependencia de `lxml`, no instalado en `ds-312`), reemplazar `findAll` (alias deprecado en `bs4 4.15.0`) por `find_all`, agregar `timeout=` y documentar dependencia de red hacia sitio externo HTTP (`compras.imss.gob.mx`) | alta |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | celda 8 | `''` (celda de código vacía al final) | ELIMINAR | Eliminar celda vacía residual | alta |
| `sesion3/DatabaseConnectors/dora-ladoctora` | archivo | `ls -la` -> `total 0` (solo `.` y `..`); `git ls-files --stage sesion3/DatabaseConnectors/dora-ladoctora` -> vacío | ELIMINAR | Directorio vacío no rastreado por Git (probable resto de repo anidado). Proponer eliminar o documentar qué proyecto debía contener | alta |
| `sesion3/scrapy/precios-del-dia` | archivo | `ls -la` -> `total 0` (solo `.` y `..`); `git ls-files --stage sesion3/scrapy/precios-del-dia` -> vacío | ELIMINAR | Directorio vacío no rastreado por Git (probable resto de proyecto Scrapy). Además `scrapy` no está instalado en `ds-312`. Proponer eliminar directorio vacío o restaurar código fuente si existe | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 1 | `<h1 style="text-align:center"> Luciano M. Guasco </h1>` / `@luchux, github.com/luchux` | ACTUALIZAR | Preservar explícitamente la autoría original de Luciano M. Guasco al adaptar/traducir objetivos, glosario y guía para `ds-312` | alta |
| `sesion3/NLTK/NLP.ipynb` | celdas 0, 2, 11, 38, 43, 60, 110, 134 | `src="http://nltk.googlecode.com/svn/trunk/doc/images/chunk-segmentation.png"` (y otros enlaces `http://` de 2013 a Tumblr/Blogspot/WordPress) | ACTUALIZAR | Google Code cerró y las URLs `http://` antiguas tienden a rotura o bloqueo mixto; verificar/sustituir imágenes por recursos locales o embebidos con atribución | alta |
| `sesion3/NLTK/NLP.ipynb` | celdas 8, 26, 27, 46, 47 | `Image(filename='imgs/viclone.png', embed=True)`, `imgs/c1.png`, `imgs/c2.png`, `imgs/ws1.png`, `imgs/ws2.png` | CORREGIR | El directorio `sesion3/NLTK/imgs/` no existe en el repositorio (`FileNotFoundError` si se re-ejecutan); aunque las salidas están embebidas, conviene extraer/guardar las imágenes o sustituir por Markdown/SVG | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 32 | `import nltk` (`ModuleNotFoundError: No module named 'nltk'` en `ds-312`) | ACTUALIZAR | `nltk` no está instalado en `ds-312`; documentar instalación en entorno o evaluar sustitución parcial / instalación controlada de `nltk` + descarga explícita de recursos (`punkt_tab`, `averaged_perceptron_tagger_eng`, `wordnet`, `maxent_ne_chunker_tab`, `words`, `stopwords`, `gutenberg`, `movie_reviews`, `brown`) | alta |
| `sesion3/NLTK/NLP.ipynb` | celdas 50, 51 | `wn.synsets('human')[0].definition` y `wn.synsets('human')[1].definition` | CORREGIR | En NLTK 3.x `.definition()` es un método (no atributo); debe invocarse con paréntesis `.definition()` | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 62 | `print tags` / `print chunker.parse(tags)` y output `NameError: name 'tags' is not defined` | CORREGIR | Sintaxis Python 2 (`SyntaxError` en Python 3.12) y variable `tags` fuera de secuencia; corregir a `print(tags)` / `print(chunker.parse(tags))` garantizando ejecución previa de celda 40 | alta |
| `sesion3/NLTK/NLP.ipynb` | celdas 74, 75, 76, 78 | `from camplight import Request, Campfire`, `from settings import CAMPFIRE_BOT`, `Request('https://commoncode.campfirenow.com', CAMPFIRE_BOT)` | ELIMINAR | Código de ejemplo privado acoplado a credenciales faltantes (`settings`), paquete no instalado (`camplight`) y sala privada de Campfire de 2013 | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 81 | `fopen = open('transcript.july','r')` / `alldays = pickle.load(fopen)` | DATOS | El archivo `transcript.july` no existe en `sesion3/NLTK/` (`FileNotFoundError`). Además en Python 3 `pickle.load` exige apertura binaria `'rb'` (y `encoding='latin1'` si el pickle fuera de Python 2). Sustituir este bloque por un corpus reproducible de NLTK o texto incluido en repo | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 90 | `freq_dist.inc(word)` | CORREGIR | `FreqDist.inc()` fue eliminado en NLTK 3.0 (`AttributeError`). Reemplazar por `freq_dist[word] += 1` | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 91 | `fig = matplotlib.pyplot.gcf()` y `freq_dist.plot(10,50,title="Test", figure=fig)` | CORREGIR | Falta `import matplotlib.pyplot as plt` (`matplotlib.pyplot` falla si no se importó `pyplot` explícitamente) y la firma de `FreqDist.plot(n, cumulative=False, ...)` en NLTK 3 ya no acepta `50` como segundo arg ni `figure=` | alta |
| `sesion3/NLTK/NLP.ipynb` | celdas 92, 97 | Celdas de código con `source` vacío (`''`) que conservan salidas previas en caché (`[u',', u'I', ...]` y `['[', 'Moby', 'Dick', ...]`) | ELIMINAR | Limpiar salidas huérfanas y eliminar celdas vacías (también celdas vacías 3-6, 9, 30, 36, 42, 44, 63, 64, 69-72, 77, 83, 84, 101-103, 111, 114, 126, 127, 129, 130, 133, 135) | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 115 | `neg_len_train = len(neg_feats)*3/4` -> `neg_feats[:neg_len_train]` y `print 'accuracy: ', nltk.classify.util.accuracy(classifier, test_feats)` | CORREGIR | En Python 3 `/` produce `float` (`TypeError` al hacer slicing); cambiar a división entera `//`. Cambiar `print` de Python 2 a `print(...)` | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 116 | `classifier.` | ELIMINAR | Celda incompleta con `SyntaxError: invalid syntax` | alta |
| `sesion3/NLTK/NLP.ipynb` | celda 125 | `best1500 = words_in_corpora.keys()[:1500]`, `shuffle(documents)`, `train_set = doc_features_set[:350]` / `test_set = doc_features_set[150:]`, `print classifier.classify(...)` | CORREGIR | Cuatro fallos en una celda: (1) `dict_keys` no soporta slicing en Python 3 (`TypeError`; usar `[w for w, _ in words_in_corpora.most_common(1500)]`), (2) `shuffle` sin semilla (`random.seed(42)`), (3) fuga de datos / traslape entre `train_set[:350]` y `test_set[150:]` (usar `test_set = doc_features_set[350:]`), (4) `print` de Python 2 (`SyntaxError`) | alta |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | metadata | `language_info.version: '3.4.1'`, tutorial original en inglés sin portada ni objetivos del curso | ACTUALIZAR | Actualizar kernel a Python 3.12, añadir objetivos/guía/glosario en español preservando la licencia BSD 3-clause y autoría original (Gaël Varoquaux, Andreas Müller, Jaques Grobler) | alta |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | celda 15 | `from sklearn.cross_validation import train_test_split` / `train_test_split(digits.data, digits.target)` | ACTUALIZAR | `sklearn.cross_validation` fue eliminado en scikit-learn 0.20 (`ModuleNotFoundError` en `sklearn 1.9.1`). Cambiar a `from sklearn.model_selection import train_test_split` y fijar `random_state=42` | alta |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | celda 23 | `X_train` con salida guardada de 2 features (`array([[ -1.83796720e-01, -7.02269406e-01], ...`) cuando `digits.data` tiene 64 | CORREGIR | Evidencia de ejecución fuera de orden (sobrescrito por celda 36). Re-ejecutar secuencialmente todas las celdas para garantizar coherencia | alta |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | celdas 24, 31 | `svm = LinearSVC(C=0.1)` y `rf = RandomForestClassifier(n_estimators=50)` | ACTUALIZAR | Fijar `random_state=42` para reproducibilidad didáctica (en `sklearn 1.9.1` con `random_state=42` converge sin warnings en `load_digits`) | media |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | celda 35 | `#%load from github` | ELIMINAR | Comentario residual vacío sin código ejecutable | alta |
| `sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb` | celda 36 | `import pylab as pl`, `from sklearn.cross_validation import train_test_split`, `from sklearn.lda import LDA`, `from sklearn.qda import QDA`, `train_test_split(X, y, test_size=.4)`, `RandomForestClassifier(max_depth=5, n_estimators=10, max_features=1)` | CORREGIR | Tres módulos eliminados en `sklearn 1.9.1` (`ModuleNotFoundError`: `sklearn.cross_validation`, `sklearn.lda`, `sklearn.qda`). Migrar a `sklearn.model_selection.train_test_split`, `sklearn.discriminant_analysis.LinearDiscriminantAnalysis` y `QuadraticDiscriminantAnalysis`; sustituir `pylab` por `matplotlib.pyplot as plt` y agregar `random_state=42` en `train_test_split` y `RandomForestClassifier` | alta |
| `sesion3/selenium-dryscrape/Dryscrape.ipynb` | celdas 0, 1, 2, 4, 6, 13, 15-21 | `import dryscrape` / `sess = dryscrape.Session(base_url = "http://www.cns.gob.mx/extraviadosWeb/portals/")` | REESCRIBIR | `dryscrape` es una librería abandonada (basada en QtWebKit/Python 2) y no existe en `ds-312`. Además el sitio gubernamental objetivo (`cns.gob.mx/extraviadosWeb`) fue dado de baja/migrado y celda 3 tiene `AttributeError: 'str' object has no attribute 'text'`. Reescribir usando `playwright` o `selenium` moderno contra un sitio sandbox o HTML local de práctica | alta |
| `sesion3/selenium-dryscrape/Dryscrape.ipynb` | celda 8, 9, 10, 11, 12 | `soup = BeautifulSoup(sess.body())`, `soup.findAll("table")...` y stdout con registros de personas extraviadas (nombre, edad, fecha, domicilio) | CORREGIR | Especificar parser `"html.parser"`, cambiar `findAll` a `find_all`, y **limpiar salidas de celda 12** por contener datos personales (PII) reales de personas reportadas como extraviadas | alta |
| `sesion3/selenium-dryscrape/output_dryscrape_*.png` | archivos | `output_dryscrape_1.png` (`792a1ff9...`) == `output_dryscrape_5.png` (`792a1ff9...`); capturas de portal de personas extraviadas | ELIMINAR | `output_dryscrape_5.png` es duplicado exacto de `output_dryscrape_1.png`; todas son capturas viejas de `dryscrape` sobre datos sensibles de personas extraviadas. Proponer eliminarlas junto con la reescritura del notebook | alta |
| `sesion3/selenium-dryscrape/Untitled.ipynb` | celdas 0, 1, 2, 3, 5, 7, 9 | `driver.get("http://www.python.org")` antes de `driver = webdriver.Chrome()`, `driver.find_element_by_name(...)`, `driver.find_element_by_xpath(...)`, `button = driver.find_element_("Submit")` | REESCRIBIR | Múltiples errores: (1) `selenium` no instalado en `ds-312`; (2) celda 1 usa `driver` antes de definirlo en celda 2 (`NameError`); (3) `find_element_by_name` y `find_element_by_xpath` fueron eliminados en Selenium 4.3+ (usar `driver.find_element(By.NAME, ...)` / `By.XPATH`); (4) celda 7 tiene método inexistente `driver.find_element_("Submit")`; (5) nombre `Untitled.ipynb` y sin Markdown | alta |
| `sesion3/.ipynb_checkpoints/`, `sesion3/*/.ipynb_checkpoints/`, `sesion3/**/.DS_Store` | archivos | 8 archivos `*-checkpoint.ipynb` y 3 archivos `.DS_Store` rastreados en Git | ELIMINAR | Eliminar checkpoints (incluido el huérfano `SQLAlchemy-checkpoint.ipynb`) y `.DS_Store` del repositorio y añadirlos a `.gitignore` | alta |

---

## 3. Paquetes faltantes en `ds-312` vs librerías abandonadas a sustituir

Verificación directa ejecutada con `mamba run -n ds-312 python -c "..."`:

| Paquete importado/referenciado en `sesion3/` | Estado en `ds-312` | Clasificación | Recomendación |
|---|---|---|---|
| `requests` (`2.34.2`), `bs4` (`4.15.0`), `scikit-learn` (`1.9.1`), `matplotlib` (`3.11.2`), `numpy` (`2.5.5`), `pandas` (`3.1.1`) | Instalados | Activos | Actualizar llamadas/APIs obsoletas (`sklearn.model_selection`, `discriminant_analysis`, `find_all`, parser `'html.parser'`) |
| `lxml` (usado implícitamente por `BeautifulSoup` en outputs antiguos) | Faltante (`ModuleNotFoundError`) | Activo (opcional) | No es necesario instalarlo si se pasa explícitamente `'html.parser'` a `BeautifulSoup` |
| `nltk` (`NLP.ipynb`) | Faltante (`ModuleNotFoundError`) | Activo | Instalar `nltk` si se conserva el módulo de NLP clásico y documentar descarga de corpus (`nltk.download(...)`), o migrar parte a `scikit-learn` / `spacy` |
| `pymongo` (`PyMongo.ipynb`) | Faltante (`ModuleNotFoundError`) | Activo (requiere daemon MongoDB) | Instalar `pymongo` solo si el curso incluye MongoDB activo (Docker/servicio), o marcar práctica como opcional |
| `selenium` (`selenium-dryscrape/Untitled.ipynb`) | Faltante (`ModuleNotFoundError`) | Activo (API 4.x cambió) | Instalar `selenium>=4` (o migrar a `playwright`) y actualizar selectores a `By.*` |
| `flask` (`flask/app.py`) | Faltante (`ModuleNotFoundError`) | Activo | Instalar `flask` solo si se enseña despliegue de microservicios API en esta sesión |
| `django` (`1.10`), `Fabric` (`1.12.0`), `pycrypto` (`2.6.1`), `django-compressor`, `django-debug-toolbar` (`django/project_name/requirements.txt`) | Faltante (`ModuleNotFoundError`) | Obsoletos / EOL (versiones de 2016) | No instalar en `ds-312`. Conservar solo como material de lectura histórica o reemplazar por ejemplo mínimo moderno |
| `scrapy` (`sesion3/scrapy/precios-del-dia` vacío) | Faltante (`ModuleNotFoundError`) | Activo (sin código en repo) | Carpeta vacía; solo instalar `scrapy` si se reconstruye el proyecto desde cero |
| `dryscrape` (`Dryscrape.ipynb`) | Faltante (`ModuleNotFoundError`) | **Abandonada** (sin mantenimiento desde ~2017, dependiente de QtWebKit/Python 2) | **Sustituir** completamente por `selenium` 4+ o `playwright` |
| `camplight` (`NLP.ipynb` celda 74) | Faltante (`ModuleNotFoundError`) | **Abandonada / servicio extinto** (cliente Campfire 2013) | **Eliminar** celdas de Campfire del notebook |

---

## 4. Propuestas de borrado, movimiento o unificación (solo propuestas)

1. **Eliminar duplicados exactos y carpetas vacías:**
   - Eliminar `sesion3/flask/project_name/` completo (`207` archivos, `2,536,664` bytes): es copia idéntica byte-a-byte de `sesion3/django/project_name/`.
   - Eliminar `sesion3/DatabaseConnectors/dora-ladoctora` y `sesion3/scrapy/precios-del-dia` (ambos directorios vacíos no rastreados por Git).
   - Eliminar `sesion3/selenium-dryscrape/output_dryscrape_5.png` (duplicado SHA-256 de `output_dryscrape_1.png`) y, al reescribir `Dryscrape.ipynb`, eliminar las 6 capturas `output_dryscrape_*.png`.
   - Eliminar los `8` archivos en `.ipynb_checkpoints/` (incluyendo `SQLAlchemy-checkpoint.ipynb` huérfano) y los `3` `.DS_Store`.
2. **Renombrado / unificación pedagógica:**
   - Renombrar `sesion3/Untitled.ipynb` a un nombre descriptivo (p. ej. `01_Consumo_API_Flask.ipynb`) y vincularlo explícitamente con `sesion3/flask/app.py`.
   - Unificar `sesion3/selenium-dryscrape/Dryscrape.ipynb` y `sesion3/selenium-dryscrape/Untitled.ipynb` en un único notebook moderno de scraping dinámico (`WebScraping_Dinamico_Selenium.ipynb` o Playwright) con objetivos y página de pruebas segura.
   - En `sesion3/django/project_name/`, decidir en Fase 2 entre: (a) conservarlo documentado como plantilla de referencia histórica de Django (`README.md` explicando por qué usa Django 1.10), o (b) retirarlo si Django sale del temario de Data Science.

---

## 5. Revisión de datos personales / privacidad (PII)

- **No existen datasets `.xlsx` ni `.csv` tabulares en `sesion3/`**, por lo que no se inspeccionaron tablas de encuestas o nóminas.
- **Hallazgo crítico de PII en salida en caché de notebook (`sesion3/selenium-dryscrape/Dryscrape.ipynb`, celda 12):**
  - El stdout guardado en la celda 12 y las capturas `output_dryscrape_*.png` contienen datos reales extraídos del portal de personas extraviadas (`extraviados.portal`), incluyendo **nombre completo, edad, fecha de extravío y domicilio/calle**.
  - **Acción recomendada en Fase 2:** Limpiar todas las salidas de `Dryscrape.ipynb` y eliminar las capturas `output_dryscrape_*.png`; reemplazar el objetivo de scraping por un sitio de práctica público sin datos personales (ej. `quotes.toscrape.com` / `books.toscrape.com` o HTML local estático).
- **Credenciales / secretos de ejemplo:**
  - `sesion3/django/project_name/project_name/settings/development.py` contiene `SECRET_KEY = "secret"` (placeholder estándar de plantilla de desarrollo, no es un secreto real de producción).
  - `sesion3/NLTK/NLP.ipynb` celda 74 hace referencia a `from settings import CAMPFIRE_BOT` (el archivo `settings.py` no fue incluido en el repo, por lo que no hay token expuesto).

---

## 6. Dependencias externas (red, servicios, descargas, archivos faltantes)

| Recurso externo / archivo | Ubicación | Estado observado |
|---|---|---|
| `https://damp-spire-78293.herokuapp.com/sentiment` | `Untitled.ipynb` (celdas 1, 3), `flask/app.py` (línea 6) | **Caído (`HTTP/2 404`** verificado con `curl -sS -I --max-time 5`) |
| `http://compras.imss.gob.mx/?P=imsscomprofich&f=...` | `DatabaseConnectors/PyMongo.ipynb` (celda 6) | Servicio externo HTTP sin TLS, acoplado a estructura HTML heredada |
| Servidor local MongoDB (`localhost:27017`, `db.queue`) | `DatabaseConnectors/PyMongo.ipynb` (celda 0) | Daemon externo no presente en `ds-312` ni colección poblada en repo |
| `http://www.cns.gob.mx/extraviadosWeb/portals/extraviados.portal` | `Dryscrape.ipynb` (celdas 1, 2, 14), `selenium-dryscrape/Untitled.ipynb` (celda 2) | Portal gubernamental externo obsoleto y con datos sensibles (PII) |
| `https://commoncode.campfirenow.com` (`camplight`) | `NLTK/NLP.ipynb` (celdas 74–76) | Servicio externo privado de 2013 y módulo `settings` inexistente |
| `transcript.july` | `NLTK/NLP.ipynb` (celda 81) | **Archivo faltante** en `sesion3/NLTK/` (`FileNotFoundError`) |
| `imgs/viclone.png`, `imgs/c1.png`, `imgs/c2.png`, `imgs/ws1.png`, `imgs/ws2.png` | `NLTK/NLP.ipynb` (celdas 8, 26, 27, 46, 47) | **Carpeta `imgs/` faltante** en `sesion3/NLTK/` |
| Corpus y modelos de NLTK (`punkt_tab`, `averaged_perceptron_tagger_eng`, `wordnet`, `maxent_ne_chunker_tab`, `words`, `stopwords`, `gutenberg`, `movie_reviews`, `brown`) | `NLTK/NLP.ipynb` (múltiples celdas) | Requieren descarga vía `nltk.download(...)` (acceso a red o caché `nltk_data`) |
| Imágenes remotas HTTP (`nltk.googlecode.com`, `tumblr.com`, `blogspot.com`, `wordpress.com`, `doobybrain.com`, `adamhoddinott.com`) | `NLTK/NLP.ipynb` (celdas 0, 2, 11, 38, 43, 60, 110, 134) | Enlaces HTTP de ~2013 (Google Code cerrado; alto riesgo de 404) |


---

## 7. Resumen de reescritura y verificación (Fase 3)

- **Estado:** **Hecho** (reescrito, validado con `nbformat` 4.5, ejecutado en limpio con `nbconvert` y verificado con `ruff check` con 0 errores).
- **Alcance respetado:** Se modificaron únicamente los archivos asignados dentro de `sesion3/` y este informe; no se tocó `sesion3/django/project_name/`.
- **Salidas de verificación ejecutadas:** `/tmp/verif_version01/sesion3/` (`01_Cliente_API_Sentimiento.ipynb`, `PyMongo.ipynb`, `NLP.ipynb`, `Chapter 2 - Introduction to Scikit-learn.ipynb`, `WebScraping_Dinamico_Selenium.ipynb`).
- **Resultado de `ruff check`:** `All checks passed!` (`0` errores) sobre los 5 notebooks y `sesion3/flask/app.py`.
- **Validación de esquema y limpieza:** Los 5 notebooks usan metadata `kernelspec` `ds-312` (`Python 3.12`), formato `nbformat` `4.5` normalizado sin advertencias (`0` warnings), `outputs=[]` y `execution_count=None` en celdas guardadas, sin rutas absolutas ni PII.

### 7.1 Detalle por archivo y cambios numéricos observados

1. **`sesion3/flask/app.py`**:
   - Eliminada la consulta a la URL caída de Heroku (`damp-spire-78293.herokuapp.com`).
   - Implementada `analizar_sentimiento(texto)` determinista por léxico bilingüe (español/inglés) con ventana de negadores e intensificadores, devolviendo `texto`, `score` entero y `etiqueta` (`positivo`, `neutro`, `negativo`), expuesta en `GET /sentiment` y `GET /`.
2. **`sesion3/01_Cliente_API_Sentimiento.ipynb`**:
   - Consumo 100% *offline* de `flask/app.py` mediante `app.test_client()` (`query_string={"text": ...}`) resolviendo `Path("flask")` de forma relativa.
   - Bloque opcional no bloqueante con `requests.get("http://127.0.0.1:5000/sentiment", params=..., timeout=5)` + `raise_for_status()` dentro de `try/except requests.RequestException`.
   - *Cambio numérico:* En lugar del escalar remoto heredado de Heroku, retorna puntajes enteros deterministas (`+3` para el saludo positivo, `-1` para `"no me gusta nada flask"`, `0` para frase neutra).
3. **`sesion3/DatabaseConnectors/PyMongo.ipynb`**:
   - Cola documental reproducible implementada en `sqlite3.connect(":memory:")` con `payload_json` (3 documentos sintéticos insertados, consultados y actualizados a `procesado`), evitando crear archivos residuales y sin requerir daemon MongoDB ni scraping real a `compras.imss.gob.mx`.
   - `BeautifulSoup(..., "html.parser")` y `find_all(...)` sobre HTML sintético local en memoria.
   - Bloque opcional con `pymongo.MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=1500)` dentro de `try/except PyMongoError`.
   - *Cambio numérico:* De `2,620–2,680` documentos dependientes del estado local histórico en MongoDB, pasa a 3 documentos sintéticos deterministas en memoria.
4. **`sesion3/NLTK/NLP.ipynb`**:
   - Preservada la autoría original de **Luciano M. Guasco** (`@luchux`). Eliminados `camplight`/`settings`, referencias rotas a `imgs/`, URLs HTTP muertas (`nltk.googlecode.com`, Tumblr, Blogspot, WordPress), la celda rota `classifier.` y celdas vacías.
   - Sustituido `transcript.july` por `data/transcript_sintetico.json` (60 mensajes sintéticos con semilla fija `42`).
   - Corregidos: `wn.synsets(...)[i].definition()`, `print(...)`, `freq_dist[word] += 1`, `freq_dist.plot(10, ..., show=False)` con `matplotlib.pyplot`, `print(chunker.parse(tags))` y `print(ne_chunk(...))` (evitando dependencia de `svgling`), división entera `//` en `movie_reviews`, `[w for w, _ in words_in_corpora.most_common(1500)]` en `brown`, `random.seed(42)` y partición sin fuga de datos (`train_set[:350]` / `test_set[350:]`).
   - *Cambios numéricos:* `movie_reviews` obtiene exactitud determinista `0.7280`; `brown` predice `'adventure'` para `'cn02'` con exactitud honesta `0.5133` sobre las 150 noticias de prueba (en el original había 200 documentos traslapados entre `[:350]` y `[150:]` y ausencia de semilla fija).
5. **`sesion3/scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb`**:
   - Preservada la autoría original (Gaël Varoquaux, Andreas Müller, Jaques Grobler) y licencia BSD 3-clause.
   - Migrados `sklearn.cross_validation` -> `sklearn.model_selection`, `sklearn.lda`/`qda` -> `sklearn.discriminant_analysis` (`LinearDiscriminantAnalysis`, `QuadraticDiscriminantAnalysis`), `pylab` -> `matplotlib.pyplot as plt`, eliminado `#%load from github` y `%matplotlib inline`.
   - Fijado `random_state=42` y `np.random.default_rng(42)`; encapsulado `StandardScaler()` dentro de `Pipeline` después de `train_test_split` para evitar fuga de datos.
   - *Cambios numéricos:* Con `random_state=42` y ejecución secuencial en `digits`, `LinearSVC` logra `0.9948` (train) / `0.9689` (test), `RandomForestClassifier` `1.0000` (train) / `0.9711` (test), `Pipeline(StandardScaler + LinearSVC)` `0.9859` / `0.9667` y `Pipeline(StandardScaler + KNeighborsClassifier)` `0.9756` (11 errores de 450), reemplazando las salidas incoherentes y sin semilla del original.
6. **`sesion3/selenium-dryscrape/WebScraping_Dinamico_Selenium.ipynb`**:
   - Unificado con `/tmp/ref_fase3/sesion3_selenium_untitled.ipynb` sin PII ni menciones al portal anterior, explicando la sustitución de `dryscrape` (abandonada) por **Selenium 4** (`By.ID`, `By.NAME`, `By.CSS_SELECTOR`, `By.XPATH`, `WebDriverWait`).
   - Carga y parseo estático de `pagina_ejemplo.html` (`0` filas visibles sin JS) y automatización real *headless* con `ChromeOptions` dentro de `try/except WebDriverException` + `finally: driver.quit()`, extrayendo `6` filas renderizadas por JS, filtrando `"Machine Learning"` (`1` fila) y restaurando con XPath (`6` filas).

### 7.2 Celdas con red o servicios externos (opcionales / no bloqueantes)

| Notebook | Celda | Dependencia opcional | Comportamiento si no está disponible |
|---|---:|---|---|
| `sesion3/01_Cliente_API_Sentimiento.ipynb` | 9 | Servidor HTTP Flask en `127.0.0.1:5000` (`requests.get(..., timeout=5)`) | Captura `requests.RequestException` e informa modo *offline* sin fallar |
| `sesion3/DatabaseConnectors/PyMongo.ipynb` | 11 | Daemon MongoDB en `localhost:27017` (`serverSelectionTimeoutMS=1500`) | Captura `PyMongoError` e informa modo *offline* sin fallar |
| `sesion3/selenium-dryscrape/WebScraping_Dinamico_Selenium.ipynb` | 5 | Navegador Chrome/ChromeDriver para Selenium 4 *headless* | Captura `WebDriverException` (en este entorno sí ejecutó Chrome *headless*) |
| `sesion3/NLTK/NLP.ipynb` | 4 | Descarga de corpus vía `nltk.download(...)` | Comentada; usa caché local en `~/nltk_data` |

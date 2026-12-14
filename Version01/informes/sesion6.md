# Diagnóstico Técnico — `sesion6/` (Fase 1, Solo Lectura)

**Entorno de verificación:** `ds-312` (Python 3.12.16, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2, requests 2.34.2, ipywidgets 8.1.9, nbformat 5.11.1).  
**Alcance:** 6 notebooks (`.ipynb`), 2 datasets CSV, 1 archivo de texto (`data/stopwords_en.txt`), 5 archivos en `.ipynb_checkpoints/` y 1 `.DS_Store`. No hay scripts `.py` en `sesion6/`.  
*(Nota: el listado de objetivos mencionaba 7 notebooks, pero en `sesion6/` existen exactamente **6** archivos `.ipynb` activos; el séptimo nombre histórico corresponde al checkpoint huérfano `sesion6/.ipynb_checkpoints/PythonRegression-checkpoint.ipynb`, cuyo notebook principal `PythonRegression.ipynb` reside en `sesion5/`).*

---

## 1. Resumen de inventario

### 1.1 Notebooks, datasets y archivos en `sesion6/`

| Archivo (relativo a `Version01`) | Tipo | Tamaño (bytes) | SHA-256 | Detalles / Dimensiones / Validación |
|---|---|---:|---|---|
| `sesion6/PythonClassification.ipynb` | Notebook | 23,809 | `f9b3e1b61ff7f2dad3c8557f290d99b583ea25212a03806d233adff1fae46239` | 28 celdas (0..27). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python2` (`2.7.10`). |
| `sesion6/PythonClustering.ipynb` | Notebook | 4,075 | `b036d253c2c1d86d27159ef1fb6d95aa76c9ddf1a4a224c516267f4c56ff7073` | 10 celdas (0..9). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python2` (`2.7.10`). |
| `sesion6/scikit-learn-svm.ipynb` | Notebook | 265,861 | `04577617cd8401df905b4c8b2efcca8f2552836b41f63fe0e37362c24d1dfc63` | 21 celdas (0..20). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python2` (`2.7.9`). |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | Notebook | 49,134 | `85e31dfb84593720d554c9376e086772881f1f75c3ba058967c6a3721ba4b027` | 39 celdas (0..38). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python3` (`3.4.1`). |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | Notebook | 59,088 | `6a88672150bf3407c875e3919bb13b2176f313b881daefe9db55f27e4dd521f7` | 32 celdas (0..31). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python3` (`3.4.3`). |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | Notebook | 436,994 | `cc3ce3d11a1ea90033fbdf68438556bc6dd93884067ce69bc1f4eca247a244e2` | 65 celdas (0..64). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python3` (`3.4.1`). |
| `sesion6/Cities.csv` | Dataset CSV | 7,130 | `a63add9d463db5ab1f702a0693b37cf000a103d396b695380896d9d45e13eda8` | Abre en pandas 3.1.1: **213 filas × 5 columnas** (`city` [str], `country` [str], `latitude` [float64], `longitude` [float64], `temperature` [float64]), 0 nulos. Usado por `PythonClassification.ipynb` y `PythonClustering.ipynb`. |
| `sesion6/Players.csv` | Dataset CSV | 23,770 | `9fd605e5b657c2add88a8f106d013fa5b0c67af4dc7323d288192c709601e8d5` | Abre en pandas 3.1.1: **595 filas × 8 columnas** (`surname` [str], `team` [str], `position` [str], `minutes` [int64], `shots` [int64], `passes` [int64], `tackles` [int64], `saves` [int64]), 0 nulos. Usado por `PythonClassification.ipynb` y `PythonClustering.ipynb`. |
| `sesion6/data/stopwords_en.txt` | Texto plano | 1,908 | `bbaf0950d2f1d0eb10681659809bc807e473e56f1c5fa99649b868393da299a8` | Abre en Python 3.12 (UTF-8): **318 líneas no vacías** (`a`..`yourselves`). Usado por `Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` (celda 24). |

### 1.2 Checkpoints, archivos de sistema y duplicación exacta con `sesion5/`

- **`.DS_Store` presente:** `sesion6/.DS_Store` (6,148 bytes, SHA-256 `7419c0500e0f50e4b7cd07389d924ca13fd24709aeaa5bcc697668432cf67f03`).
- **`.ipynb_checkpoints/` presente** en `sesion6/.ipynb_checkpoints/` (5 archivos):
  - `Chapter 2 - Supervised Learning - Text Classification with Naive Bayes-checkpoint.ipynb` | 49,134 bytes | `85e31dfb84593720d554c9376e086772881f1f75c3ba058967c6a3721ba4b027`
  - `Neural-Networks-with-TensorFlow-checkpoint.ipynb` | 436,994 bytes | `cc3ce3d11a1ea90033fbdf68438556bc6dd93884067ce69bc1f4eca247a244e2`
  - `PythonClassification-checkpoint.ipynb` | 12,867 bytes | `72b1cf284d778366db392a03c028ba87e2160bf8272379a36250520021fe4706`
  - `PythonClustering-checkpoint.ipynb` | 3,815 bytes | `751f62e96576d9d0535fef8ca8167edf617f7d5aa457d9cf15072bccc97e271f`
  - `PythonRegression-checkpoint.ipynb` | 7,509 bytes | `2b6481ddc3b544a3b0f1d0f100b16886800f79469a1ee60497f2ca0ba353da18` (**huérfano** en `sesion6/`, corresponde a `sesion5/PythonRegression.ipynb`).
- **Cruce exacto de SHA-256 con `sesion5/`:**
  - `sesion6/PythonClassification.ipynb` == `sesion5/PythonClassification.ipynb` (`f9b3e1b61ff7f2dad3c8557f290d99b583ea25212a03806d233adff1fae46239`, 23,809 bytes).
  - `sesion6/PythonClustering.ipynb` == `sesion5/PythonClustering.ipynb` (`b036d253c2c1d86d27159ef1fb6d95aa76c9ddf1a4a224c516267f4c56ff7073`, 4,075 bytes).
  - `sesion6/Cities.csv` == `sesion5/Cities.csv` (`a63add9d463db5ab1f702a0693b37cf000a103d396b695380896d9d45e13eda8`, 7,130 bytes).
  - `sesion6/Players.csv` == `sesion5/Players.csv` (`9fd605e5b657c2add88a8f106d013fa5b0c67af4dc7323d288192c709601e8d5`, 23,770 bytes).
  - Los 3 checkpoints `PythonClassification-checkpoint.ipynb`, `PythonClustering-checkpoint.ipynb` y `PythonRegression-checkpoint.ipynb` en `sesion6/.ipynb_checkpoints/` tienen exactamente los mismos SHA-256 que los de `sesion5/.ipynb_checkpoints/`.
  - `sesion6/data/stopwords_en.txt` no está duplicado en ninguna otra sesión del repositorio.

---

## 2. Tabla de hallazgos

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion6/PythonClassification.ipynb`, `sesion6/PythonClustering.ipynb` | archivo | SHA-256 `f9b3e1b61ff7f2dad3c8557f290d99b583ea25212a03806d233adff1fae46239` == `sesion5/PythonClassification.ipynb`; SHA-256 `b036d253c2c1d86d27159ef1fb6d95aa76c9ddf1a4a224c516267f4c56ff7073` == `sesion5/PythonClustering.ipynb` | ELIMINAR | Definir una única ubicación para Clasificación y Clustering (pertenecen temáticamente a ML / `sesion6` o a `sesion5`, no a ambas) y eliminar las copias duplicadas tras validar la reorganización. | alta |
| `sesion6/Cities.csv`, `sesion6/Players.csv` | archivo | SHA-256 `a63add9d...` == `sesion5/Cities.csv`; SHA-256 `9fd605e5...` == `sesion5/Players.csv` | DATOS | Mantener solo en la sesión donde queden `PythonClassification.ipynb` / `PythonClustering.ipynb` (o centralizar en `data/` compartido). | alta |
| `sesion6/PythonClassification.ipynb` | metadata | `"kernelspec": {"display_name": "IPython (Python 2)", "language": "python", "name": "python2"}` y `"version": "2.7.10"` | ACTUALIZAR | Actualizar kernelspec a Python 3 (`python3` / `ds-312`, `3.12`) si el notebook permanece en `sesion6`. | alta |
| `sesion6/PythonClassification.ipynb` | celda 1..2 | `import csv` (celda 1) e `import os` (celda 2) | ELIMINAR | Eliminar imports sin uso; añadir `train_test_split` y `accuracy_score` en la celda de imports. | alta |
| `sesion6/PythonClassification.ipynb` | celda 3 | `f = open('Cities.csv','rU')` (`ValueError: invalid mode: 'rU'`), `cities.ix[i]['temperature']` (`AttributeError: 'DataFrame' object has no attribute 'ix'`) y `print "cold:", ...` | CORREGIR | Cargar con `pd.read_csv('Cities.csv')`, categorizar con `pd.cut(...)` sin `.ix` y usar `print(...)` de Python 3. | alta |
| `sesion6/PythonClassification.ipynb` | celda 4 | `# Hola Mundo` / `Aquí muestro la tabla para ver los valores` | ELIMINAR | Eliminar celda borrador residual (o redactar encabezados formales al traducir el notebook). | alta |
| `sesion6/PythonClassification.ipynb` | celda 6 | `print 'Training set', numtrain, 'items'` / `print'Test set', numtest, 'items'` y `citiesTrain = cities[0:numtrain]` | REESCRIBIR | Actualizar `print(...)` y reemplazar el corte secuencial por `train_test_split(..., test_size=0.15, random_state=42, stratify=cities['category'])`. | alta |
| `sesion6/PythonClassification.ipynb` | celda 7, 12, 13 | `numtrain` (celda 7), `.78*numtest` (celda 12), `numtest*.22` (celda 13) | ELIMINAR | Eliminar celdas exploratorias sueltas residuales. | alta |
| `sesion6/PythonClassification.ipynb` | celda 11, 16, 18, 20, 22, 23, 25, 27 | `citiesTest.ix[numtrain+i]['category']`, `playersTest.ix[numtrain+i]['position']` (`AttributeError`), `print 'Accuracy:', float(correct)/float(numtest)` | CORREGIR | Sustituir `.ix` y los bucles manuales por `accuracy_score(...)`, actualizar `print(...)` y añadir `random_state=42` a `DecisionTreeClassifier` (celdas 18, 22) y `RandomForestClassifier` (celdas 20, 23). | alta |
| `sesion6/PythonClassification.ipynb` | celda 15 | `f = open('Players.csv','rU')` (`ValueError: invalid mode: 'rU'`), `print 'Training set', numtrain, 'items'`, `players[0:numtrain]` | CORREGIR | Usar `pd.read_csv('Players.csv')`, `print(...)` y `train_test_split(..., test_size=0.05, random_state=42, stratify=players['position'])`. | alta |
| `sesion6/PythonClustering.ipynb` | metadata | `"kernelspec": {"display_name": "IPython (Python 2)", "language": "python", "name": "python2"}` y `"version": "2.7.10"` | ACTUALIZAR | Actualizar kernelspec y `language_info` a Python 3 (`3.12`). | alta |
| `sesion6/PythonClustering.ipynb` | celda 1..2 | `import csv`, `%matplotlib inline` (con stderr de Python 2.7 `'/usr/local/lib/python2.7/site-packages/matplotlib/font_manager.py:273...'`), `import os` | ACTUALIZAR | Eliminar `import csv`, `import os` y `%matplotlib inline`; limpiar outputs heredados de Python 2.7. | alta |
| `sesion6/PythonClustering.ipynb` | celda 3, 8 | `f = open('Cities.csv','rU')` y `f = open('Players.csv','rU')` (`ValueError: invalid mode: 'rU'`) | CORREGIR | Sustituir por `pd.read_csv('Cities.csv')` y `pd.read_csv('Players.csv')`. | alta |
| `sesion6/PythonClustering.ipynb` | celda 4, 5, 6, 9 | `cluster.KMeans(10)`, `cluster.KMeans(5)`, `cluster.KMeans(3)` y `print centroids` (celda 6) | CORREGIR | Cambiar `print centroids` a `print(centroids)`, explicitar `n_clusters=...` y fijar `random_state=42` en todos los `KMeans`; revisar coherencia entre features de ajuste (`tackles`, `passes`) y ejes graficados (`minutes`, `passes`) en celda 9. | alta |
| `sesion6/scikit-learn-svm.ipynb` | metadata | `"kernelspec": {"display_name": "Python 2", "language": "python", "name": "python2"}` y `"version": "2.7.9"` | ACTUALIZAR | Actualizar kernelspec y `language_info` a Python 3 (`3.12`), preservando la atribución a Jake VanderPlas (`celda 1`). | alta |
| `sesion6/scikit-learn-svm.ipynb` | celda 2 | `%matplotlib inline`, `from sklearn.linear_model import LinearRegression`, `from scipy import stats`, `import pylab as pl` | ACTUALIZAR | Eliminar `%matplotlib inline` e imports sin uso (`LinearRegression`, `stats`, `pylab`). | alta |
| `sesion6/scikit-learn-svm.ipynb` | celda 5 | `from sklearn.datasets.samples_generator import make_blobs` (`ModuleNotFoundError: No module named 'sklearn.datasets.samples_generator'`) | CORREGIR | Cambiar a `from sklearn.datasets import make_blobs`. | alta |
| `sesion6/scikit-learn-svm.ipynb` | celda 9 | `P[i, j] = clf.decision_function([xi, yj])` (`ValueError: Expected 2D array, got 1D array instead`) | CORREGIR | Cambiar a `P[i, j] = clf.decision_function([[xi, yj]])[0]` (o vectorizar con `clf.decision_function(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)`). | alta |
| `sesion6/scikit-learn-svm.ipynb` | celda 13 | `from IPython.html.widgets import interact` (`ModuleNotFoundError: No module named 'IPython.html'`) y `interact(plot_svm, N=[10, 200], kernel='linear');` | CORREGIR | Reemplazar import por `from ipywidgets import interact`; corregir `N=(10, 200, 10)` (en `ipywidgets 8` una lista `[10, 200]` crea un selector discreto de 2 valores) y eliminar `kernel='linear'` (o añadir parámetro `kernel` a `plot_svm`, de lo contrario lanza `TypeError`). | alta |
| `sesion6/scikit-learn-svm.ipynb` | celda 15 | `from sklearn.datasets.samples_generator import make_circles` (`ModuleNotFoundError`) y `make_circles(100, factor=.1, noise=.1)` sin `random_state` | CORREGIR | Cambiar a `from sklearn.datasets import make_circles` y fijar `random_state=42`. | alta |
| `sesion6/scikit-learn-svm.ipynb` | celda 17 | `interact(plot_3D, elev=[-90, 90], azip=(-180, 180));` (typo `azip` en lugar de `azim`) | CORREGIR | Corregir parámetro `azim=(-180, 180)` y rango `elev=(-90, 90)`. Considerar también `plt.figure()` + `add_subplot(111, projection='3d')` para compatibilidad limpia en matplotlib 3.11. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | metadata | `"version": "3.4.1"` en `language_info` | ACTUALIZAR | Actualizar `language_info.version` a `3.12` y re-ejecutar con outputs limpios. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 4 | `%pylab inline` | ACTUALIZAR | Eliminar `%pylab inline` (contamina el espacio de nombres) y conservar los imports explícitos necesarios (`numpy`, `matplotlib.pyplot`, `sklearn`). | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 6 | `news = fetch_20newsgroups(subset='all')` | DATOS | Documentar dependencia de descarga (~14 MB desde Internet si no está en caché de scikit-learn) y evaluar manejo de caché local o `try/except` informativo; considerar `remove=('headers', 'footers', 'quotes')` por privacidad y realismo. | media |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 16 | `from sklearn.cross_validation import cross_val_score, KFold` (`ModuleNotFoundError`), `cv = KFold(len(y), K, shuffle=True, random_state=0)` y stderr guardado de sklearn 0.18 | CORREGIR | Reemplazar por `from sklearn.model_selection import cross_val_score, KFold` y `cv = KFold(n_splits=K, shuffle=True, random_state=0)`. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 18 | `('vect', HashingVectorizer(non_negative=True))` (`TypeError: HashingVectorizer.__init__() got an unexpected keyword argument 'non_negative'`) | CORREGIR | Reemplazar por `HashingVectorizer(alternate_sign=False)`. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 20..21 | Texto Markdown `ur"\b\w\w+\b"` y `ur"\b[a-z0-9_\-\.]+[a-z][a-z0-9_\-\.]+\b"` (prefijo `ur` inválido en Python 3) | ACTUALIZAR | Actualizar explicación Markdown para eliminar el prefijo `ur` heredado de Python 2 (la celda 21 ya usa `r"..."`). | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 24..29 | `for line in open('data/stopwords_en.txt', 'r').readlines(): result.add(line.strip())` (devuelve `set`) y `TfidfVectorizer(stop_words=stop_words, ...)` (`InvalidParameterError: The 'stop_words' parameter of TfidfVectorizer must be a str among {'english'}, an instance of 'list' or None. Got ... instead.`) | CORREGIR | Usar `with open('data/stopwords_en.txt', 'r', encoding='utf-8') as f:` y devolver una `list` ordenada (`sorted(result)` o `[line.strip() for line in f if line.strip()]`), nunca un `set`. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 36..37 | `clf_7.named_steps['vect'].get_feature_names()` (`AttributeError: 'TfidfVectorizer' object has no attribute 'get_feature_names'`) | CORREGIR | Reemplazar por `get_feature_names_out()` en ambas celdas. | alta |
| `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` | celda 38 | `` (celda de código vacía al final) | ELIMINAR | Eliminar celda vacía residual. | alta |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | metadata | `"version": "3.4.3"` en `language_info` | ACTUALIZAR | Actualizar `language_info.version` a `3.12` y añadir objetivos, tips y glosario en español preservando las referencias de celda 30. | alta |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 5 | `from scipy.misc import comb` (`ImportError: cannot import name 'comb' from 'scipy.misc'`) | CORREGIR | Cambiar a `from scipy.special import comb`. | alta |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 8 | `sns.set(style='whitegrid', context='notebook')` y `%matplotlib inline` | ACTUALIZAR | Actualizar `sns.set_theme(style='whitegrid', context='notebook')` y eliminar `%matplotlib inline`. | media |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 10 | `for k, (train, test) in enumerate(kfold):` (`TypeError: 'StratifiedKFold' object is not iterable`) y `metrics.accuracy_score(...)` sin `from sklearn import metrics` (`NameError: name 'metrics' is not defined`) | CORREGIR | Importar `from sklearn import metrics`, iterar con `for k, (train, test) in enumerate(kfold.split(X, y)):` e indexar `y` de forma segura (`y.iloc[train]` si es Series o convirtiendo `y = np.asarray(y)`). | alta |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 11 | `from sklearn.cross_validation import train_test_split, StratifiedKFold` (`ModuleNotFoundError`), `StratifiedKFold(y=y, n_folds=10, random_state=1)` (`TypeError`), `BaggingClassifier(base_estimator=tree, ...)` (`TypeError`), `AdaBoostClassifier(base_estimator=tree, ...)` (`TypeError`) | CORREGIR | Cambiar import a `from sklearn.model_selection import StratifiedKFold` (eliminar `train_test_split` sin uso), usar `StratifiedKFold(n_splits=10, shuffle=True, random_state=1)` y cambiar `base_estimator=tree` por `estimator=tree` en `BaggingClassifier` y `AdaBoostClassifier`. | alta |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 13, 22 | `url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data'` y `.../breast-cancer-wisconsin/wdbc.data` | DATOS | Aunque hoy responden HTTP 200, dependen de red; considerar `sklearn.datasets.load_wine()` / `load_breast_cancer()` o respaldo local en `data/` para ejecución offline reproducible. | media |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 18 | `url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/pima-indians-diabetes/pima-indians-diabetes.data'` (verificación HEAD: **HTTP 404**) | CORREGIR | El enlace de UCI está roto (404). Sustituir por dataset equivalente disponible en OpenML/local o dataset integrado (`load_diabetes` binarizado / archivo CSV en `data/`). | alta |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 27 | `url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/statlog/german/german.data-numeric'` y `pd.read_table(url, header=None, sep='\\s+')` | DATOS | Depende de red (HTTP 200); considerar respaldo local o `fetch_openml('credit-g')` / `pd.read_csv(..., sep=r'\s+')` con alternativa offline. | media |
| `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` | celda 31 | `` (celda de código vacía) | ELIMINAR | Eliminar celda vacía residual. | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | metadata | `"version": "3.4.1"` en `language_info` y `"widgets": {"state": ...}` (versión `1.2.0`) | ACTUALIZAR | Actualizar `language_info.version` a `3.12` y limpiar metadata de widgets heredados. | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 1 | `import tensorflow as tf` (`ModuleNotFoundError: No module named 'tensorflow'`), `%matplotlib inline`, `from scipy import optimize`, `from sklearn import datasets` | REESCRIBIR | `tensorflow` no está instalado en `ds-312` (y todo el notebook usa TF 0.x/1.x). Decidir en Fase 2: (a) instalar `tensorflow` 2.x en `ds-312` o crear entorno DL dedicado y reescribir el notebook en TF 2 / Keras (`tf.keras`), o (b) reimplementar con `scikit-learn` (`MLPClassifier` / `SGDRegressor`) o PyTorch según el stack del curso. Eliminar `%matplotlib inline` e imports sin uso (`optimize`, `datasets`). | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 2, 3, 4, 5, 45 | Enlaces de imágenes Droplr `http://d.pr/i/9AMK+`, `4IWA+`, `105b5+`, `14BS1+`, `1Bp4+` (`http://d.pr/i/9AMK+` devuelve HTTP 429) | ACTUALIZAR | Reemplazar diagramas alojados en `d.pr` por diagramas locales SVG/PNG o diagramas generados con Matplotlib/Mermaid para no depender de enlaces externos inestables. | media |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 6, 8 | `from IPython.html.widgets import interact` (`ModuleNotFoundError: No module named 'IPython.html'`) | CORREGIR | Cambiar a `from ipywidgets import interact`. | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 14, 16, 17, 23, 25, 27, 35, 39, 41, 44, 46, 47, 52, 55, 60 | APIs de TensorFlow 0.x/1.x eliminadas: `tf.initialize_all_variables()`, `tf.Session()`, `tf.get_default_graph()`, `tf.placeholder()`, `tf.mul()`, `tf.train.GradientDescentOptimizer`, `tf.train.AdamOptimizer`, `tf.random_normal`, `tf.nn.softmax_cross_entropy_with_logits(pred, y)` | REESCRIBIR | Migrar completamente de grafos estáticos + `Session` + `placeholder` + `tf.mul` a ejecución eager / `tf.keras` (TensorFlow 2.x) o `MLPClassifier` de scikit-learn. Fijar semillas (`rng = np.random.default_rng(42)` / `tf.random.set_seed(42)`). | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 49 | `faces = fetch_lfw_people(min_faces_per_person=60)` | DATOS | Descarga ~200 MB del dataset LFW desde Internet si no está en caché; documentar requisito de red o evaluar alternativa ligera (`load_digits`) para pruebas rápidas offline. | media |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 59..60 | `total_batch = int(1000/batch_size)` (`10`) vs `np.split(faces_train, batch_size)` (`batch_size = 100`, genera 100 lotes de 10 muestras) y `avg_cost += c / total_batch` | CORREGIR | Error de lógica en mini-batches: `np.split(arr, 100)` crea 100 splits (no lotes de tamaño 100), inflando `avg_cost` 10×. Corregir al reescribir con `tf.data.Dataset.from_tensor_slices(...).batch(batch_size)` o `model.fit(..., batch_size=100)`. | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 62..63 | `import tflearn` (`ModuleNotFoundError: No module named 'tflearn'`), `input_data(shape=[None, 2914, 2914, 1], ...)`, `fully_connected(network, 10, ...)`, `run_id='convnet_mnist'` | REESCRIBIR | `tflearn` es una librería **abandonada** incompatible con Python 3.12 / TF 2. Además la celda 63 (sin ejecutar, `exec=None`) tiene errores de forma (`faces_train` es `(1000, 2914)`, no `(N, 2914, 2914, 1)`) y de clases (`n_classes=8`, no `10`). Reescribir la sección CNN usando `tf.keras.Sequential` (con `Reshape((62, 47, 1))` y `Dense(8, activation='softmax')`) o eliminarla si no se instala TF2. | alta |
| `sesion6/Neural-Networks-with-TensorFlow.ipynb` | celda 64 | `[Machine Learning: An Algorithmic Perspective](Machine Learning: An Algorithmic Perspectivehttp://seat.massey.ac.nz/personal/s.r.marsland/MLBook.html)` | CORREGIR | Corregir enlace Markdown malformado en la bibliografía. | alta |
| `sesion6/.ipynb_checkpoints/*`, `sesion6/.DS_Store` | archivo | 5 checkpoints (`Chapter 2...`, `Neural-Networks...`, `PythonClassification...`, `PythonClustering...`, `PythonRegression-checkpoint.ipynb`) + `.DS_Store` | ELIMINAR | Eliminar `.ipynb_checkpoints/` y `.DS_Store` en la limpieza de Fase 2 (en particular `PythonRegression-checkpoint.ipynb` es huérfano). | alta |
| Todos los notebooks de `sesion6/` | celda 0..N | Ninguno incluye sección estandarizada en español de objetivos, tips ni glosario | REESCRIBIR | Añadir portada/objetivos, tips prácticos y glosario en español en Fase 2, preservando créditos/referencias originales. | media |

---

## 3. Paquetes faltantes en `ds-312` vs librerías abandonadas a sustituir

### 3.1 Paquetes faltantes en `ds-312`
Verificados mediante importación directa en `ds-312`:
- **`tensorflow`:** **NO instalado** (`ModuleNotFoundError: No module named 'tensorflow'`). Requerido por `Neural-Networks-with-TensorFlow.ipynb` (actualmente escrito para TF 0.x/1.x). Si en Fase 2 se decide mantener el notebook con TensorFlow, deberá instalarse TensorFlow 2.x (compatible con Python 3.12) y reescribirse por completo a `tf.keras` / TF 2; alternativamente, reescribir con `scikit-learn` (`MLPClassifier`) o `pytorch` según el diseño curricular.
- **`tflearn`:** **NO instalado** (`ModuleNotFoundError: No module named 'tflearn'`). **Librería abandonada** (sin mantenimiento activo ni soporte para Python 3.12 / TF 2.x). **No instalar; sustituir** por `tf.keras` (Keras 3 / `tensorflow.keras`).
- **Paquetes ya presentes en `ds-312`:** `scikit-learn 1.9.1`, `scipy 1.18.1`, `pandas 3.1.1`, `numpy 2.5.5`, `matplotlib 3.11.2`, `seaborn 0.13.2`, `IPython 9.19.1`, `ipywidgets 8.1.9`.

### 3.2 Librerías, módulos y APIs obsoletas/eliminadas a sustituir
Verificados en `ds-312` con sus errores literales:
- `open(..., 'rU')` → `ValueError: invalid mode: 'rU'` (eliminado en Python 3.11+). Sustituir por `pd.read_csv('archivo.csv')`.
- `DataFrame.ix[...]` → `AttributeError: 'DataFrame' object has no attribute 'ix'` (eliminado en pandas 1.0). Sustituir por `.iloc` / `.loc` o `pd.cut` / `accuracy_score`.
- Sentencias `print ...` sin paréntesis → `SyntaxError` en Python 3.
- `sklearn.cross_validation` → `ModuleNotFoundError` (eliminado en scikit-learn 0.20). Sustituir por `sklearn.model_selection` (`KFold(n_splits=...)`, `StratifiedKFold(n_splits=..., shuffle=True, random_state=...)`).
- `sklearn.datasets.samples_generator` → `ModuleNotFoundError` (eliminado en scikit-learn 0.24). Importar `make_blobs` y `make_circles` desde `sklearn.datasets`.
- `HashingVectorizer(non_negative=True)` → `TypeError: ... unexpected keyword argument 'non_negative'` (eliminado en scikit-learn 0.21). Usar `HashingVectorizer(alternate_sign=False)`.
- `TfidfVectorizer(stop_words=set(...))` → `InvalidParameterError` en scikit-learn 1.9.1. Convertir `stop_words` a `list` (`sorted(stop_words)`).
- `TfidfVectorizer.get_feature_names()` → `AttributeError` (eliminado en scikit-learn 1.2). Sustituir por `.get_feature_names_out()`.
- `BaggingClassifier(base_estimator=...)` y `AdaBoostClassifier(base_estimator=...)` → `TypeError: ... unexpected keyword argument 'base_estimator'` (eliminado en scikit-learn 1.4). Sustituir por `estimator=...`.
- `StratifiedKFold` iterado directamente (`for ... in kfold:`) → `TypeError: 'StratifiedKFold' object is not iterable`. Usar `kfold.split(X, y)`.
- `clf.decision_function([xi, yj])` (entrada 1D) → `ValueError: Expected 2D array, got 1D array instead`. Usar `[[xi, yj]]` o evaluación vectorizada sobre `meshgrid`.
- `scipy.misc.comb` → `ImportError: cannot import name 'comb' from 'scipy.misc'` (eliminado en SciPy 1.3). Sustituir por `from scipy.special import comb`.
- `IPython.html.widgets.interact` → `ModuleNotFoundError: No module named 'IPython.html'`. Sustituir por `from ipywidgets import interact`.
- APIs TensorFlow 0.x/1.x (`tf.initialize_all_variables`, `tf.Session`, `tf.placeholder`, `tf.mul`, `tf.train.*Optimizer`, `tf.random_normal`) → incompatibles con TF 2.x; migrar a `tf.keras` / Eager execution.

---

## 4. Propuestas de borrado, movimiento o unificación (solo propuestas)

1. **Deduplicación con `sesion5/` (prioridad alta):**
   - `PythonClassification.ipynb` y `PythonClustering.ipynb` (más `Cities.csv` y `Players.csv`) están duplicados byte a byte en `sesion5/` y `sesion6/`.
   - Por coherencia temática (`sesion5` = introducción/regresión/exploración con Pandas, `sesion6` = Machine Learning clásico y Redes Neuronales), se propone conservar `PythonRegression.ipynb` en `sesion5/` y dejar `PythonClassification.ipynb` y `PythonClustering.ipynb` exclusivamente en `sesion6/` (eliminando los duplicados de la otra carpeta), **o bien** centralizar `Cities.csv` y `Players.csv` en una carpeta común según la decisión global del curso.
2. **Limpieza de residuos de sistema y checkpoints:**
   - Eliminar `sesion6/.ipynb_checkpoints/` completo (los 5 archivos, incluido el checkpoint huérfano `PythonRegression-checkpoint.ipynb`).
   - Eliminar `sesion6/.DS_Store`.
   - Eliminar celdas vacías/borrador (`PythonClassification.ipynb` celdas 4, 7, 12, 13; `Chapter 2` celda 38; `ML-CSCE-685` celda 31).
3. **Decisión de stack para `Neural-Networks-with-TensorFlow.ipynb`:**
   - Decidir si se agrega `tensorflow` (2.x) al entorno `ds-312` para reescribir el notebook en `tf.keras` (eliminando `tflearn`), o si se traslada a un módulo de Deep Learning con entorno separado.

---

## 5. Revisión de datos personales / privacidad (PII)

- **`sesion6/Cities.csv`** (213 × 5): ciudades europeas, país, coordenadas y temperatura promedio. **Sin PII.**
- **`sesion6/Players.csv`** (595 × 8): apellidos de futbolistas (`surname`), selección (`team`), `position` y estadísticas deportivas públicas (`minutes`, `shots`, `passes`, `tackles`, `saves`). Sin RFC, CURP, correos, teléfonos, domicilios ni salarios. **Riesgo de PII bajo / datos deportivos públicos.**
- **`sesion6/data/stopwords_en.txt`** (318 palabras): lista léxica en inglés. **Sin PII.**
- **Datasets externos descargados por notebooks:**
  - `fetch_20newsgroups(subset='all')` en `Chapter 2` (celda 6) descarga mensajes históricos de Usenet (~1990s) que incluyen encabezados con direcciones de correo públicas históricas si no se usa `remove=('headers', 'footers', 'quotes')`.
  - `fetch_lfw_people` en `Neural-Networks-with-TensorFlow.ipynb` (celda 49) descarga rostros y nombres de figuras públicas políticas (Ariel Sharon, Colin Powell, George W. Bush, etc.).

---

## 6. Dependencias externas (red, servicios, descargas, archivos faltantes)

- **Archivos locales faltantes:** ninguno; `Cities.csv`, `Players.csv` y `data/stopwords_en.txt` existen en `sesion6/` y abren correctamente en `ds-312`.
- **Descargas de datasets vía scikit-learn:**
  - `Chapter 2` (celda 6): `fetch_20newsgroups(subset='all')` requiere Internet la primera vez (~14 MB).
  - `Neural-Networks-with-TensorFlow.ipynb` (celda 49): `fetch_lfw_people(min_faces_per_person=60)` requiere Internet la primera vez (~200 MB).
- **URLs de UCI en `ML-CSCE-685` (verificadas con petición `HEAD`):**
  - `https://archive.ics.uci.edu/ml/machine-learning-databases/pima-indians-diabetes/pima-indians-diabetes.data` (celda 18): **HTTP 404 (enlace roto / dataset retirado de UCI)**.
  - `wine/wine.data` (celda 13), `breast-cancer-wisconsin/wdbc.data` (celda 22) y `statlog/german/german.data-numeric` (celda 27): responden **HTTP 200**, pero dependen de conectividad a Internet en tiempo de ejecución.
- **Imágenes externas en `Neural-Networks-with-TensorFlow.ipynb`:**
  - 5 enlaces cortos de Droplr (`http://d.pr/i/9AMK+`, `4IWA+`, `105b5+`, `14BS1+`, `1Bp4+`) en celdas 2, 3, 4, 5 y 45 (`http://d.pr/i/9AMK+` devuelve **HTTP 429**).
  - `https://www.tensorflow.org/images/logo-alt@2x.png` (celda 10): **HTTP 200**.

---

## 7. Resumen de reescritura y verificación (Fase 3)

- **Estado:** **Hecho y verificado** (6/6 notebooks reescritos, validados y ejecutados sin errores).
- **Notebooks verificados (kernel `ds-312`, `nbformat` 4.5 normalizado, `outputs=[]` en repositorio):**
  1. `sesion6/PythonClassification.ipynb` -> salida ejecutada en `/tmp/verif_version01/sesion6/PythonClassification.ipynb`
  2. `sesion6/PythonClustering.ipynb` -> salida ejecutada en `/tmp/verif_version01/sesion6/PythonClustering.ipynb`
  3. `sesion6/scikit-learn-svm.ipynb` -> salida ejecutada en `/tmp/verif_version01/sesion6/scikit-learn-svm.ipynb`
  4. `sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` -> salida ejecutada en `/tmp/verif_version01/sesion6/Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb`
  5. `sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb` -> salida ejecutada en `/tmp/verif_version01/sesion6/ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb`
  6. `sesion6/Neural-Networks-with-TensorFlow.ipynb` -> salida ejecutada en `/tmp/verif_version01/sesion6/Neural-Networks-with-TensorFlow.ipynb`
- **Linting (`ruff check sesion6`):** **0 errores** (`All checks passed!`).
- **Validación estructural (`nbformat.validate`):** **0 errores y 0 warnings**, sin rutas absolutas ni celdas vacías, y todas las rutas relativas (`../sesion5/Cities.csv`, `../sesion5/Players.csv`, `data/stopwords_en.txt`, `data/pima_diabetes.csv`, `data/german_credit.csv`) verificadas.
- **Cambios numéricos principales explicados:**
  - `PythonClassification.ipynb`: al sustituir el corte secuencial de filas por `train_test_split(..., stratify=..., random_state=42)` y añadir `Pipeline([("scaler", StandardScaler()), ...])` (con `n_estimators=100` en Random Forest y `random_state=42`), los conjuntos de prueba son balanceados y sin sesgo de ordenamiento, obteniendo exactitudes en prueba de *Cities*: KNN `0.7812`, Decision Tree `0.8438`, Random Forest `0.8125`, GaussianNB `0.8125`; *Players*: KNN `0.6333`, Decision Tree `0.6667`, Random Forest `0.5667`, GaussianNB `0.6333`.
  - `PythonClustering.ipynb`: al aplicar `StandardScaler` dentro de `Pipeline` y `n_init="auto"`, los centroides de temperatura en escala original resultaron `[5.82, 9.6, 15.14]` °C y la gráfica de jugadores aclara el espacio de ajuste (`tackles` vs `passes`) frente a la proyección (`minutes` vs `passes`).
  - `Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb`: al incorporar `remove=('headers', 'footers', 'quotes')` por privacidad y realismo (evitando memorizar cabeceras con correos históricos), la validación cruzada 5-fold progresa de `0.613` (`CountVectorizer`) -> `0.668` (`TfidfVectorizer`) -> `0.678` (`token_pattern`) -> `0.718` (`stop_words`) -> `0.763` (`alpha=0.01`), con exactitud en prueba de `0.7615` (frente al ~0.91 original con encabezados).
  - `ML-CSCE-685...ipynb`: con `StratifiedKFold(n_splits=10, shuffle=True, random_state=1)`, `Pipeline` + `StandardScaler` y `scikit-learn 1.9.1` sobre los 4 datasets offline, las exactitudes test promedio fueron: Wine (`DT 0.927`, `Bagging 0.955`, `AdaBoost 0.944`, `RF 0.989`), Pima Diabetes (`DT 0.708`, `Bagging 0.769`, `AdaBoost 0.711`, `RF 0.752`), Breast Cancer (`DT 0.928`, `Bagging 0.961`, `AdaBoost 0.939`, `RF 0.954`) y German Credit (`DT 0.692`, `Bagging 0.775`, `AdaBoost 0.691`, `RF 0.762`).
  - `Neural-Networks-with-TensorFlow.ipynb`: sustituida la implementación obsoleta de TF 0.x/1.x y `tflearn` por `MLPRegressor` y `MLPClassifier` de `scikit-learn` con `Pipeline` + `StandardScaler` y `load_digits()` (1797 imágenes 8×8, 10 clases offline), alcanzando `0.9733` (`relu`, `alpha=1e-4`) y `0.9756` (`relu`, `alpha=0.01`) en prueba, y corrigiendo el bug de partición `np.split` del original.
- **Celdas opcionales / dependencia de red:** únicamente la celda 6 de `Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb` intenta descargar `fetch_20newsgroups(subset="all", remove=("headers", "footers", "quotes"))`; está protegida con `try/(OSError, TimeoutError, URLError)` y cambia automáticamente a un corpus sintético multiclase reproducible (semilla `42`) si no hay conectividad. Los otros 5 notebooks son **100% offline**.

# Diagnóstico Técnico — `sesion5/` (Fase 1, Solo Lectura)

**Entorno de verificación:** `ds-312` (Python 3.12.16, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, matplotlib 3.11.2, nbformat 5.11.1).  
**Alcance:** 3 notebooks (`.ipynb`), 2 datasets (`.csv`) y 3 archivos en `.ipynb_checkpoints/`. No hay scripts `.py` en `sesion5/`.

---

## 1. Resumen de inventario

### 1.1 Notebooks y Datasets en `sesion5/`

| Archivo (relativo a `Version01`) | Tipo | Tamaño (bytes) | SHA-256 | Detalles / Dimensiones / Validación |
|---|---|---:|---|---|
| `sesion5/PythonRegression.ipynb` | Notebook | 92,236 | `20c0fed0d4db0fd594b5a151c76d21e7dc3f6daacc32ae5bdf93c22b8c68d1b2` | 19 celdas (0..18). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python2` (`2.7.10`). |
| `sesion5/PythonClassification.ipynb` | Notebook | 23,809 | `f9b3e1b61ff7f2dad3c8557f290d99b583ea25212a03806d233adff1fae46239` | 28 celdas (0..27). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python2` (`2.7.10`). |
| `sesion5/PythonClustering.ipynb` | Notebook | 4,075 | `b036d253c2c1d86d27159ef1fb6d95aa76c9ddf1a4a224c516267f4c56ff7073` | 10 celdas (0..9). `nbformat` 4.0 (`nbformat.validate`: OK). Kernel `python2` (`2.7.10`). |
| `sesion5/Cities.csv` | Dataset CSV | 7,130 | `a63add9d463db5ab1f702a0693b37cf000a103d396b695380896d9d45e13eda8` | Abre en pandas 3.1.1: **213 filas × 5 columnas** (`city` [str], `country` [str], `latitude` [float64], `longitude` [float64], `temperature` [float64]), 0 nulos. Usado por los 3 notebooks. |
| `sesion5/Players.csv` | Dataset CSV | 23,770 | `9fd605e5b657c2add88a8f106d013fa5b0c67af4dc7323d288192c709601e8d5` | Abre en pandas 3.1.1: **595 filas × 8 columnas** (`surname` [str], `team` [str], `position` [str], `minutes` [int64], `shots` [int64], `passes` [int64], `tackles` [int64], `saves` [int64]), 0 nulos. Usado por los 3 notebooks. |

### 1.2 Checkpoints y duplicados entre sesiones

- **`.ipynb_checkpoints/` presente** en `sesion5/.ipynb_checkpoints/`:
  - `sesion5/.ipynb_checkpoints/PythonRegression-checkpoint.ipynb` | 7,509 bytes | SHA-256 `2b6481ddc3b544a3b0f1d0f100b16886800f79469a1ee60497f2ca0ba353da18`
  - `sesion5/.ipynb_checkpoints/PythonClassification-checkpoint.ipynb` | 12,867 bytes | SHA-256 `72b1cf284d778366db392a03c028ba87e2160bf8272379a36250520021fe4706`
  - `sesion5/.ipynb_checkpoints/PythonClustering-checkpoint.ipynb` | 3,815 bytes | SHA-256 `751f62e96576d9d0535fef8ca8167edf617f7d5aa457d9cf15072bccc97e271f`
  - Nota: no existe `.DS_Store` en `sesion5/`.
- **Cruce de hashes con `sesion6/`:**
  - `sesion5/Cities.csv` (`sha256=a63add9d463db5ab1f702a0693b37cf000a103d396b695380896d9d45e13eda8`, 7,130 bytes) es **idéntico byte a byte** a `sesion6/Cities.csv` (`sha256=a63add9d463db5ab1f702a0693b37cf000a103d396b695380896d9d45e13eda8`, 7,130 bytes).
  - `sesion5/Players.csv` (`sha256=9fd605e5b657c2add88a8f106d013fa5b0c67af4dc7323d288192c709601e8d5`, 23,770 bytes) es **idéntico byte a byte** a `sesion6/Players.csv` (`sha256=9fd605e5b657c2add88a8f106d013fa5b0c67af4dc7323d288192c709601e8d5`, 23,770 bytes).

---

## 2. Tabla de hallazgos

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|---|---|---|---|---|---|
| `sesion5/PythonRegression.ipynb` | metadata | `"kernelspec": {"display_name": "IPython (Python 2)", "language": "python", "name": "python2"}` y `"version": "2.7.10"` | ACTUALIZAR | Actualizar kernelspec y `language_info` al kernel Python 3 (`ds-312` / `python3`, `3.12`). | alta |
| `sesion5/PythonRegression.ipynb` | celda 1 | `import csv` / `%matplotlib inline` y stderr guardado `'/usr/local/lib/python2.7/site-packages/matplotlib/font_manager.py:273: UserWarning: Matplotlib is building the font cach'` | ACTUALIZAR | Eliminar `import csv` (sin uso) y `%matplotlib inline` (innecesario en Jupyter moderno); limpiar outputs heredados de Python 2.7 y re-ejecutar. | alta |
| `sesion5/PythonRegression.ipynb` | celda 2 | `import os` | ELIMINAR | Eliminar import `os` sin uso en todo el notebook. | alta |
| `sesion5/PythonRegression.ipynb` | celda 3 | `f = open('Cities.csv','rU')` / `cities = pd.read_csv(f)` (en `ds-312`: `ValueError: invalid mode: 'rU'`) | CORREGIR | Reemplazar por `cities = pd.read_csv('Cities.csv')` (evita modo `'rU'` eliminado en Python 3.11+ y file handle sin cerrar). | alta |
| `sesion5/PythonRegression.ipynb` | celda 10 | `print 'Correlation coefficient for latitude versus temperature:', cc` y `print 'Correlation coefficient for longitude versus temperature:', cc` | CORREGIR | Convertir a función `print(...)` de Python 3 (p. ej. f-strings). | alta |
| `sesion5/PythonRegression.ipynb` | celda 11 | `# in Norway, France, and Turkey` vs `train = cities[(cities.country=='Denmark') \| (cities.country=='France') \| (cities.country=='United Kingdom')]` | CORREGIR | Alinear el comentario con los países realmente filtrados (`Denmark`, `France`, `United Kingdom`) o viceversa. | alta |
| `sesion5/PythonRegression.ipynb` | celda 11 | `name = raw_input('Enter city name (or "quit" to quit): ')` y `print 'City not in dataset'` | CORREGIR | Reemplazar `raw_input` por `input` y `print` por `print(...)`. Adicionalmente, considerar convertir el bucle `while True:` en una función `predecir_temperatura(nombre_ciudad)` con ejemplos no bloqueantes para permitir ejecución automática con `nbconvert`. | alta |
| `sesion5/PythonRegression.ipynb` | celda 11 | `print 'Predicted temperature:', a * float(city.latitude) + b` / `print 'Actual temperature:', float(city.temperature)` (en `ds-312`: `TypeError: float() argument must be a string or a real number, not 'Series'`) | CORREGIR | En pandas 3.1 / Python 3.12 `float(Series)` falla con `TypeError`. Reemplazar por `float(city['latitude'].iloc[0])` y `float(city['temperature'].iloc[0])` (además maneja posibles ciudades repetidas). | alta |
| `sesion5/PythonRegression.ipynb` | celda 13 | `` (celda de código vacía) | ELIMINAR | Eliminar celda de código vacía residual. | alta |
| `sesion5/PythonRegression.ipynb` | celda 14 | `f = open('Players.csv','rU')` / `players = pd.read_csv(f)` (`ValueError: invalid mode: 'rU'`) | CORREGIR | Reemplazar por `players = pd.read_csv('Players.csv')`. | alta |
| `sesion5/PythonRegression.ipynb` | celda 15..18 | `# From the players data, compute and plot a linear regression...` / `# SUPER BONUS!!` (solo comentarios sin código ni guía resuelta) | REESCRIBIR | Estructurar los ejercicios en español con objetivos claros, consigna en Markdown y celdas base/solución verificables; añadir también objetivos, tips y glosario al inicio del notebook. | media |
| `sesion5/PythonClassification.ipynb` | metadata | `"kernelspec": {"display_name": "IPython (Python 2)", "language": "python", "name": "python2"}` y `"version": "2.7.10"` | ACTUALIZAR | Actualizar kernelspec y `language_info` a Python 3 (`3.12`). | alta |
| `sesion5/PythonClassification.ipynb` | celda 1..2 | `import csv` (celda 1) e `import os` (celda 2) | ELIMINAR | Eliminar `import csv` e `import os`, ninguno se utiliza en el notebook; añadir imports modernos (`train_test_split`, `accuracy_score`) en celda 1. | alta |
| `sesion5/PythonClassification.ipynb` | celda 3 | `f = open('Cities.csv','rU')`, `cities.ix[i]['temperature']` (en `ds-312`: `ValueError: invalid mode: 'rU'` y `AttributeError: 'DataFrame' object has no attribute 'ix'`) y `print "cold:", ...` | CORREGIR | Cargar con `pd.read_csv('Cities.csv')`, sustituir bucle con `.ix` por `pd.cut(...)` (o `.loc` / `np.select`) y actualizar `print(...)` a Python 3. | alta |
| `sesion5/PythonClassification.ipynb` | celda 4 | `# Hola Mundo` / `Aquí muestro la tabla para ver los valores` | ELIMINAR | Eliminar celda Markdown de prueba/borrador residual en medio del notebook en inglés (o integrar la redacción al unificar idioma del notebook). | alta |
| `sesion5/PythonClassification.ipynb` | celda 6 | `print 'Training set', numtrain, 'items'` / `print'Test set', numtest, 'items'` y split secuencial `citiesTrain = cities[0:numtrain]` / `citiesTest = cities[numtrain:numitems]` | REESCRIBIR | Corregir `print(...)` y reemplazar el corte secuencial sin aleatorización por `train_test_split(..., test_size=0.15, random_state=42, stratify=cities['category'])` para evitar sesgos de orden y fijar semilla. | alta |
| `sesion5/PythonClassification.ipynb` | celda 7 | `numtrain` | ELIMINAR | Eliminar celda exploratoria ad-hoc de ejecución en vivo. | alta |
| `sesion5/PythonClassification.ipynb` | celda 11 | `citiesTest.ix[numtrain+i]['category']` (`AttributeError: 'DataFrame' object has no attribute 'ix'`) y `print 'Predicted:', ...` / `print 'Accuracy:', float(correct)/float(numtest)` | CORREGIR | Sustituir `.ix` y el bucle manual por `accuracy_score(citiesTest['category'], predictions)` (o `classifier.score(...)`), y `print(...)` de Python 3. | alta |
| `sesion5/PythonClassification.ipynb` | celda 12..13 | `.78*numtest` (celda 12) y `numtest*.22` (celda 13) | ELIMINAR | Eliminar celdas aritméticas sueltas residuales de clase en vivo. | alta |
| `sesion5/PythonClassification.ipynb` | celda 15 | `f = open('Players.csv','rU')`, `print 'Training set', numtrain, 'items'`, `print'Test set', numtest, 'items'` y corte secuencial `players[0:numtrain]` sin semilla | REESCRIBIR | Usar `pd.read_csv('Players.csv')`, `print(...)` y `train_test_split(..., test_size=0.05, random_state=42, stratify=players['position'])` (Nota: en las celdas 15..27 no hay outputs guardados). | alta |
| `sesion5/PythonClassification.ipynb` | celda 16 | `playersTest.ix[numtrain+i]['position']` (`AttributeError`) y `print 'Accuracy:', float(correct)/float(numtest)` | CORREGIR | Sustituir `.ix` por evaluación vectorizada con `accuracy_score` / `.score()` y `print(...)` de Python 3. | alta |
| `sesion5/PythonClassification.ipynb` | celda 18 | `dt = DecisionTreeClassifier(min_samples_split=10)`, `citiesTest.ix[numtrain+i]['category']`, `print 'Accuracy:'...` | CORREGIR | Añadir `random_state=42` a `DecisionTreeClassifier`, eliminar `.ix` usando `accuracy_score` y actualizar `print(...)`. | alta |
| `sesion5/PythonClassification.ipynb` | celda 20 | `rf = RandomForestClassifier(n_estimators=10)`, `citiesTest.ix[numtrain+i]['category']`, `print 'Accuracy:'...` | CORREGIR | Añadir `random_state=42` a `RandomForestClassifier`, eliminar `.ix` usando `accuracy_score` y actualizar `print(...)`. | alta |
| `sesion5/PythonClassification.ipynb` | celda 22 | `dt = DecisionTreeClassifier(min_samples_split=10)`, `playersTest.ix[numtrain+i]['position']`, `print 'Accuracy:'...` | CORREGIR | Añadir `random_state=42` a `DecisionTreeClassifier`, eliminar `.ix` usando `accuracy_score` y actualizar `print(...)`. | alta |
| `sesion5/PythonClassification.ipynb` | celda 23 | `rf = RandomForestClassifier(n_estimators=10)`, `playersTest.ix[numtrain+i]['position']`, `print 'Accuracy:'...` | CORREGIR | Añadir `random_state=42` a `RandomForestClassifier`, eliminar `.ix` usando `accuracy_score` y actualizar `print(...)`. | alta |
| `sesion5/PythonClassification.ipynb` | celda 25 | `citiesTest.ix[numtrain+i]['category']`, `print 'Accuracy:'...` | CORREGIR | Eliminar `.ix` usando `accuracy_score` y actualizar `print(...)`. | alta |
| `sesion5/PythonClassification.ipynb` | celda 27 | `playersTest.ix[numtrain+i]['position']`, `print 'Accuracy:'...` | CORREGIR | Eliminar `.ix` usando `accuracy_score` y actualizar `print(...)`. | alta |
| `sesion5/PythonClassification.ipynb` | celda 0..27 | Notebook sin sección de objetivos, tips ni glosario; mezcla inglés original con celda en español (`celda 4`) | REESCRIBIR | Estandarizar en español con objetivos, tips, matriz de confusión / `classification_report` breve y glosario al final. | media |
| `sesion5/PythonClustering.ipynb` | metadata | `"kernelspec": {"display_name": "IPython (Python 2)", "language": "python", "name": "python2"}` y `"version": "2.7.10"` | ACTUALIZAR | Actualizar kernelspec y `language_info` a Python 3 (`3.12`). | alta |
| `sesion5/PythonClustering.ipynb` | celda 1..2 | `import csv` (celda 1), `%matplotlib inline` con stderr de Python 2.7 (`'/usr/local/lib/python2.7/site-packages/matplotlib/font_manager.py:273...'`), e `import os` (celda 2) | ACTUALIZAR | Eliminar `import csv`, `import os` y `%matplotlib inline`; limpiar outputs de Python 2.7. | alta |
| `sesion5/PythonClustering.ipynb` | celda 3 | `f = open('Cities.csv','rU')` / `cities = pd.read_csv(f)` (`ValueError: invalid mode: 'rU'`) | CORREGIR | Reemplazar por `cities = pd.read_csv('Cities.csv')`. | alta |
| `sesion5/PythonClustering.ipynb` | celda 4 | `kmeans = cluster.KMeans(10)` | ACTUALIZAR | Explicitar `n_clusters=10` y fijar `random_state=42` para reproducibilidad; añadir etiquetas de ejes (`plt.xlabel`, `plt.ylabel`, `plt.title`). | alta |
| `sesion5/PythonClustering.ipynb` | celda 5 | `kmeans = cluster.KMeans(5)` | ACTUALIZAR | Explicitar `n_clusters=5` y fijar `random_state=42`. | alta |
| `sesion5/PythonClustering.ipynb` | celda 6 | `kmeans = cluster.KMeans(3)` y `print centroids` | CORREGIR | Cambiar `print centroids` a `print(centroids)`, explicitar `n_clusters=3` y fijar `random_state=42`. | alta |
| `sesion5/PythonClustering.ipynb` | celda 8 | `f = open('Players.csv','rU')` / `players = pd.read_csv(f)` (`ValueError: invalid mode: 'rU'`) | CORREGIR | Reemplazar por `players = pd.read_csv('Players.csv')`. | alta |
| `sesion5/PythonClustering.ipynb` | celda 9 | `kmeans = cluster.KMeans(3)` / `kmeans.fit(players[['tackles','passes']])` / `plt.scatter(players['minutes'], players['passes'], c=labels)` | ACTUALIZAR | Explicitar `n_clusters=3`, fijar `random_state=42`, añadir título/ejes y aclarar en el gráfico si los ejes deben coincidir con las variables de entrenamiento (`tackles` vs `passes`) o documentar por qué se proyecta sobre `minutes` vs `passes`. | media |
| `sesion5/PythonClustering.ipynb` | celda 0..9 | Celdas 3..9 sin ejecutar (`exec=None`), sin objetivos, tips ni glosario | REESCRIBIR | Añadir objetivos, tips (escalado previo con `StandardScaler` cuando las escalas difieren) y glosario; ejecutar todas las celdas para guardar outputs limpios. | media |
| `sesion5/.ipynb_checkpoints/*` | archivo | 3 archivos checkpoint (`PythonRegression-checkpoint.ipynb`, `PythonClassification-checkpoint.ipynb`, `PythonClustering-checkpoint.ipynb`) | ELIMINAR | Eliminar la carpeta `.ipynb_checkpoints/` al limpiar/modernizar la sesión. | alta |
| `sesion5/Cities.csv`, `sesion5/Players.csv` | archivo | Duplicados exactos de `sesion6/Cities.csv` (`sha256=a63add...`) y `sesion6/Players.csv` (`sha256=9fd605...`) | DATOS | Evaluar centralización en una carpeta `data/` compartida o mantener copia local si se prioriza independencia por sesión (ver sección 4). | media |

---

## 3. Paquetes faltantes en `ds-312` vs librerías abandonadas a sustituir

- **Paquetes faltantes en `ds-312`:** **Ninguno**. Todas las librerías utilizadas por los 3 notebooks (`pandas`, `numpy`, `matplotlib`, `scikit-learn`, más módulos estándar `csv`/`os` que ni siquiera se usan) ya están instaladas y actualizadas en `ds-312` (`pandas 3.1.1`, `numpy 2.5.5`, `matplotlib 3.11.2`, `scikit-learn 1.9.1`).
- **APIs / sintaxis obsoletas o eliminadas a sustituir:**
  - `open(..., 'rU')`: el modo `'U'` (universal newlines) fue eliminado en Python 3.11+ (`ValueError: invalid mode: 'rU'`). Sustituir directamente por `pd.read_csv('archivo.csv')`.
  - `DataFrame.ix[...]`: eliminado en pandas >= 1.0 (`AttributeError: 'DataFrame' object has no attribute 'ix'`). Sustituir por `.iloc` / `.loc` o mejor aún por operaciones vectorizadas (`pd.cut`, `accuracy_score`).
  - `float(Series)` sobre Series de 1 elemento: eliminado/prohibido en pandas moderno (`TypeError: float() argument must be a string or a real number, not 'Series'`). Sustituir por `.iloc[0]` / `.item()`.
  - `raw_input(...)` y sentencia `print ...` sin paréntesis: eliminados en Python 3 (`NameError` y `SyntaxError`).
  - Nota sobre divisiones enteras: todas las divisiones observadas en `sesion5/` son `float(correct)/float(numtest)` en `PythonClassification.ipynb` (celdas 11, 16, 18, 20, 22, 23, 25, 27); no hay divisiones `int/int` cuyo significado cambie al migrar de Python 2 a Python 3, aunque `float(...)` ya es redundante en Python 3.

---

## 4. Propuestas de borrado, movimiento o unificación (solo propuestas)

1. **Borrado de checkpoints:** eliminar `sesion5/.ipynb_checkpoints/` (3 archivos obsoletos).
2. **Limpieza de celdas residuales:**
   - En `PythonRegression.ipynb`: eliminar `celda 13` (vacía) y los `import csv`, `import os` sin uso.
   - En `PythonClassification.ipynb`: eliminar `celda 4` (`# Hola Mundo`), `celda 7` (`numtrain`), `celda 12` (`.78*numtest`), `celda 13` (`numtest*.22`), e `import csv`, `import os`.
   - En `PythonClustering.ipynb`: eliminar `import csv`, `import os`.
3. **Datasets duplicados con `sesion6/` (`Cities.csv` y `Players.csv`):**
   - Ambos archivos son idénticos por SHA-256 en `sesion5/` y `sesion6/`.
   - *Opción A (centralización):* mover una única copia a `data/Cities.csv` y `data/Players.csv` en la raíz del curso y cargar con `../data/Cities.csv` / `../data/Players.csv`.
   - *Opción B (independencia por carpeta):* mantener las copias en `sesion5/` y `sesion6/` si se desea que cada carpeta sea descargable y autocontenida para el alumno. Se recomienda decidir el criterio de forma uniforme para todo `Version01`.
4. **Orden pedagógico sugerido:** mantener los 3 notebooks separados por tema (Regresión, Clasificación, Clustering) y numerarlos consistentemente si el curso adopta prefijos numéricos en la Fase 2.

---

## 5. Revisión de datos personales / privacidad (PII)

- `sesion5/Cities.csv` (213 filas × 5 columnas): solo contiene nombres de ciudades europeas, países, latitud, longitud y temperatura promedio. **Sin PII.**
- `sesion5/Players.csv` (595 filas × 8 columnas): contiene únicamente el apellido (`surname`), selección nacional (`team` — 32 selecciones), `position` (`midfielder`, `defender`, `goalkeeper`, `forward`) y métricas deportivas públicas (`minutes`, `shots`, `passes`, `tackles`, `saves`). No contiene RFC, CURP, correos, teléfonos, domicilios ni datos financieros/sensibles. **Riesgo de PII bajo / datos deportivos públicos.**
- Ninguno de los 3 notebooks imprime datos sensibles ni credenciales.

---

## 6. Dependencias externas (red, servicios, descargas, archivos faltantes)

- **Red / servicios externos:** ninguno. Los 3 notebooks trabajan exclusivamente con los CSV locales `Cities.csv` y `Players.csv` en la misma carpeta.
- **Archivos faltantes:** ninguno; tanto `Cities.csv` como `Players.csv` existen en `sesion5/` y abren correctamente con `pd.read_csv` en `ds-312`.
- **Bloqueo interactivo:** `sesion5/PythonRegression.ipynb` (`celda 11`) contiene un bucle infinito `while True: raw_input(...)` que bloquearía una ejecución automática (`nbconvert --execute` o `papermill`) si no se refactoriza a función con ejemplos parametrizados.

---

## 7. Resumen de reescritura y verificación (Fase 3)

- **Estado:** **Hecho / Verificado**
- **Notebooks procesados y verificados en `sesion5/`:**
  - `sesion5/PythonRegression.ipynb` (28 celdas totales: 12 Markdown, 16 código; `nbformat` 4.5 normalizado con IDs únicos; `kernelspec` = `Python 3.12 (ds-312)` / `ds-312`; `outputs = []` y `execution_count = None` en el archivo guardado).
  - *Nota de alcance:* `PythonClassification.ipynb` y `PythonClustering.ipynb` fueron movidos/unificados en `sesion6/` durante la Fase 2; en `sesion5/` permanecen únicamente `PythonRegression.ipynb`, `Cities.csv` y `Players.csv`.
- **Salidas de ejecución en limpio (`nbconvert --execute`):**
  - Generadas en `/tmp/verif_version01/sesion5/PythonRegression.ipynb` (407,344 bytes) con `ExecutePreprocessor.kernel_name=ds-312`, código de salida `0` y sin errores ni advertencias.
- **Validación de esquema y linting:**
  - `nbformat.validate(nb)`: sin errores ni warnings (`[]`).
  - `ruff check sesion5/PythonRegression.ipynb`: `All checks passed!` (0 errores). No existen archivos `.py` en `sesion5/`.
  - Rutas absolutas (`<HOME_MACOS>/`, `/home/`, `C:\`): 0 ocurrencias; todas las lecturas usan `pathlib.Path("Cities.csv")` y `pathlib.Path("Players.csv")`.
- **Cambios principales y análisis de resultados numéricos:**
  - Eliminación de `import csv`, `import os`, `%matplotlib inline` y la celda 13 vacía; migración de `open(..., 'rU')` a `pd.read_csv(Path(...))`, `print` a `print(...)` con f-strings, `float(Series)` a `.iloc[0]` y corrección del comentario contradictorio de países (`Denmark`, `France`, `United Kingdom`).
  - **Resultados numéricos originales conservados:** en `Cities.csv`, la recta global con `np.polyfit` ($a = -0.436019$, $b = 30.208704$), las correlaciones ($r_{\text{lat}} = -0.824105$, $r_{\text{lon}} = -0.169308$), el subconjunto `Denmark`/`France`/`United Kingdom` ($a = -0.238736$, $b = 21.380849$) y la predicción para `Albacete` ($12.07\text{ °C}$) coinciden exactamente con el notebook original.
  - **Extensiones modernas (`SEED = 42`):** sección `scikit-learn` con `Pipeline([("scaler", StandardScaler()), ("reg", LinearRegression())])` y `train_test_split(..., test_size=0.2, random_state=42)` sobre `Cities.csv` ($R^2 = 0.5981$, $\text{MAE} = 1.4137\text{ °C}$); y resolución en español de los 4 ejercicios sobre `Players.csv` (incluyendo comparación por posición y regresión múltiple con `Pipeline` + `ColumnTransformer`: $R^2$ sube de $0.5900$ a $0.6843$ y el $\text{MAE}$ baja de $30.66$ a $25.40$ pases).
  - **Secciones pedagógicas añadidas:** Objetivos de la sesión, Tips junto a las celdas clave (incluyendo ejemplo comentado de `input()` interactivo), Conceptos básicos y complementarios, Glosario y Qué cambió respecto a la versión original.
- **Celdas con red, servicios externos o interactividad bloqueante:**
  - Ninguna celda requiere red ni servicios externos (usa exclusivamente `Cities.csv` y `Players.csv` locales).
  - El bucle original `while True: raw_input(...)` fue refactorizado en las funciones no bloqueantes `predecir_temperatura(nombre_ciudad)` (probada con `"Albacete"`, `"Marseille"`, `"Edinburgh"`, `"Abisko"`, `"Ciudad Inexistente"`) y `predecir_pases(apellido)` (probada con `"Belhadj"`, `"Messi"`, `"Iniesta"`, `"Pepe"`, `"Apellido Inexistente"`).

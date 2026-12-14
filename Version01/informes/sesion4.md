# Diagnóstico Técnico — `sesion4/` (Fase 1, Solo Lectura)

**Entorno evaluado:** `ds-312` (Python 3.12.16, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2, nbformat 5.11.1, requests 2.34.2, Pillow 13.0.0).  
**Alcance:** Carpeta `sesion4/` en `<HOME_USUARIO>/Documents/GitHub/Datajupyer/Version01`.

---

## 1. Resumen de Inventario

### 1.1 Notebooks (`.ipynb`)

Todos validados con `nbformat.validate(..., as_version=nbformat.NO_CONVERT)`:

| Archivo | Tamaño (bytes) | SHA-256 | Formato | Kernel / `language_info.version` | Celdas | `nbformat.validate` |
| --- | ---: | --- | --- | --- | ---: | --- |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | 269,506 | `be5ff24fbf78e679db61e17ea0b0f27029a196d32b893f87247f16e69c579ffb` | nbformat 4.0 | `python2` (`IPython (Python 2)`) / `2.7.10` | 184 | OK |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | 265,891 | `890836e961b9bb33a245c97815186e1e71316ac25513f3287ac11a0dd11529d3` | nbformat 4.0 | `python3` (`Python 3`) / `3.4.1` | 129 | OK |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | 102,827 | `0ead59487b87a2e808397adf4ccbaeb5b389ee9bc3d1aed1875f808cc8f43c34` | nbformat 4.0 | `python3` (`Python 3`) / `3.4.1` | 50 | OK |

### 1.2 Datasets, imágenes, HTML y artefactos

No existen scripts `.py` en `sesion4/`.

| Archivo | Tamaño (bytes) | SHA-256 | Dimensiones / Tipo en `ds-312` | Referenciado por |
| --- | ---: | --- | --- | --- |
| `sesion4/train.csv` | 60,302 | `4a437fde05fe5264e1701a7387ac6fb75393772ba38bb2c9c566405af5af4bd7` | CSV `(891, 12)` | `Sesión 1` (celda 16), `Sesión 2` (celda 7) |
| `sesion4/datasets/SampleBusiness-Customers.csv` | 6,887 | `50b2219391499e1cd8924dd6ac64a9949af525caad2b610540592b7f8421fadb` | CSV `(500, 3)` | `Sesion 3` (celda 3) |
| `sesion4/datasets/SampleBusiness-Orders.csv` | 356,956 | `1a2531961cc0f570b8c254a6175ca039906da9d427f60acb01d6e52a214d8ee0` | CSV `(10000, 6)` | `Sesion 3` (celda 3) |
| `sesion4/datasets/SampleBusiness-Products.csv` | 370 | `11bd8550ab2ba5099a1e5561f0bca94cdafbf2f75d6d4d0afc363d354b1a3696` | CSV `(10, 4)` | `Sesion 3` (celda 3) |
| `sesion4/datasets/SampleBusiness-Promotions.csv` | 99 | `2c51f682bf2cfd8a7fcde9f39d0d890ae69002afbb739916f178dfe95be66399` | CSV `(5, 2)` | `Sesion 3` (celda 3) |
| `sesion4/datasets/NYC-GraffitiSightings.csv` | 2,330,697 | `7d04239df627d277120da20e121bebb839e63965288f2d11ff0b59912b0b9c40` | CSV `(14518, 11)` | `Sesion 3` (celda 37) |
| `sesion4/datasets/NYC-SubwayEntrances.csv` | 236,890 | `818559e2a2ca3c08b00e43951fac81784770a392f42a8bd583363b2629a64046` | CSV `(1904, 5)` | `Sesion 3` (celda 37) |
| `sesion4/datasets/NYC-311-ServiceRequests.h5` | 2,441,960 | `e1bc3c3a9bb569ff4243227898ba9835a2626537b06c660f00ac3deb3b852bc1` | **Falla lectura** (`ImportError: Import pytables failed.`) | **Huérfano** (ningún notebook del repo) |
| `sesion4/probfunc.png` | 22,006 | `94314745bc76d555ab67257db98d9d3897c958c8f176c89202864fa75e805725` | PNG `RGB` `(605, 288)` | `Sesión 1` (celda 88: `<img src="./probfunc.png" />`) |
| `sesion4/osm.html` | 3,555 | `6d8b92d483868f018f1f660bd216c3443091cdc5b89c30b6d0c359902b117744` | HTML generado por `folium` (129 líneas) | `Sesion 3` (celda 35: `map_osm.create_map(path='osm.html')`) |

### 1.3 Esquema de columnas y nulos de datasets CSV verificados en `ds-312`

- `sesion4/train.csv` `(891, 12)`: `PassengerId (int64, 0 nulos)`, `Survived (int64, 0)`, `Pclass (int64, 0)`, `Name (str, 0)`, `Sex (str, 0)`, `Age (float64, 177)`, `SibSp (int64, 0)`, `Parch (int64, 0)`, `Ticket (str, 0)`, `Fare (float64, 0)`, `Cabin (str, 687)`, `Embarked (str, 2)`.  
  *(Nota de duplicidad en repo: `sesion2/2.- Scientific Python Stack y Big Data Engineering/train.csv` pesa 61,194 bytes con SHA-256 `7d118fef8b6ccf7f81111877bc388536f7b1e498a655e3d649d19aaa010e9f6f`, distinto de `sesion4/train.csv` de 60,302 bytes).*
- `sesion4/datasets/SampleBusiness-Customers.csv` `(500, 3)`: `CustomerID (int64, 0)`, `CustomerName (str, 0)`, `CustomerState (str, 0)`.
- `sesion4/datasets/SampleBusiness-Orders.csv` `(10000, 6)`: `OrderID (int64, 0)`, `OrderDateTime (str -> datetime64 con parse_dates=[1], rango 2012-01-01 00:32:28 a 2012-06-30 23:53:21, 0)`, `CustomerID (int64, 0)`, `ProductID (int64, 0)`, `ProductQuantity (int64, 0)`, `PromotionID (int64, 0)`.
- `sesion4/datasets/SampleBusiness-Products.csv` `(10, 4)`: `ProductID (int64, 0)`, `ProductName (str, 0)`, `ProductCost (int64, 0)`, `ProductPrice (int64, 0)`.
- `sesion4/datasets/SampleBusiness-Promotions.csv` `(5, 2)`: `PromotionID (int64, 0)`, `PromotionName (str, 0)`.
- `sesion4/datasets/NYC-GraffitiSightings.csv` `(14518, 11)`: `Incident Address Display (str, 0)`, `Borough (str, 0)`, `Community Board (str, 0)`, `Police Precinct (str, 0)`, `City Council District (float64, 325)`, `Created Date (str, 0)`, `Status (str, 0)`, `Resolution Action (str, 0)`, `Closed Date (str, 4471)`, `X Coordinate (float64, 325)`, `Y Coordinate (float64, 325)`.
- `sesion4/datasets/NYC-SubwayEntrances.csv` `(1904, 5)`: `OBJECTID (int64, 0)`, `Shape (str, 0)`, `NAME (str, 0)`, `URL (str, 0)`, `LINE (str, 0)`.

### 1.4 Checkpoints y archivos ocultos detectados

Existen carpetas y archivos residuales que no deben permanecer en el repositorio limpio:
- `sesion4/.ipynb_checkpoints/3.- Sesión 1 Probabilidad y Estadística-checkpoint.ipynb` (252,290 bytes, SHA-256 `abec787c44e1b42cc7fc395847bf028574d213b05de1f4240be6d5f9e1683629`, 179 celdas).
- `sesion4/.ipynb_checkpoints/3.- Sesión 2 Análisis Exploratorio-checkpoint.ipynb` (222,243 bytes, SHA-256 `a2dcbb3894ef5e797f831b3e88ae178d907f47a67145da805c2f8e426b49b60e`, 127 celdas).
- `sesion4/.DS_Store` (6,148 bytes, SHA-256 `f1490a2e72d7352437a87d3bc067636267db6e1a384aa16f097623f3b8d74ce`).
- `sesion4/datasets/.DS_Store` (6,148 bytes, SHA-256 `7b8a166bb41aeef3792ffb02b08d4e4ce5a7886c6cde5d214fed4922c9cab5e1`).

---

## 2. Tabla de Hallazgos

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
| --- | --- | --- | --- | --- | --- |
| `sesion4/.ipynb_checkpoints/` | archivo | `3.- Sesión 1 Probabilidad y Estadística-checkpoint.ipynb` (252290 bytes) y `3.- Sesión 2 Análisis Exploratorio-checkpoint.ipynb` (222243 bytes) | `ELIMINAR` | Eliminar `sesion4/.ipynb_checkpoints/` y añadir `.ipynb_checkpoints/` a `.gitignore`. | alta |
| `sesion4/.DS_Store`, `sesion4/datasets/.DS_Store` | archivo | `sesion4/.DS_Store` (`f1490a2e72d7352437a87d3bc067636267db6e1a384aa16f097623f3b8d74ce`) y `sesion4/datasets/.DS_Store` (`7b8a166bb41aeef3792ffb02b08d4e4ce5a7886c6cde5d214fed4922c9cab5e1`) | `ELIMINAR` | Eliminar ambos `.DS_Store` y mantener `.DS_Store` en `.gitignore`. | alta |
| `sesion4/datasets/NYC-311-ServiceRequests.h5` | archivo | `ImportError: Import pytables failed. Use pip, conda, or your preferred package management tool to install the pytables package.` (2,441,960 bytes; sin referencias en ningún `.ipynb`) | `ELIMINAR` | Eliminar dataset huérfano en formato HDF5/PyTables no utilizado por ningún notebook (o convertir a Parquet/CSV si se decidiera crear un ejercicio nuevo). | alta |
| `sesion4/osm.html` | archivo | `map_osm.create_map(path='osm.html')` en celda 35; HTML con `https://rawgit.com/lvoogdt/Leaflet.awesome-markers/...` y `center:[45.5236, -122.675]` | `ELIMINAR` | Eliminar artefacto generado antiguo (o regenerarlo en tiempo de ejecución desde `Sesion 3` si se conserva un mapa interactivo con `folium` o `plotly`). | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | metadata | `"kernelspec": {"display_name": "IPython (Python 2)", "language": "python", "name": "python2"}, "language_info": {..., "pygments_lexer": "ipython2", "version": "2.7.10"}` | `ACTUALIZAR` | Migrar metadata del kernel a `python3` / Python 3.12 (`ds-312`). | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 16 | `from __future__ import division` | `ACTUALIZAR` | Eliminar `from __future__ import division` (innecesario en Python 3). | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 26 | `dataAverages = data.mean()` -> en `ds-312`: `TypeError: Cannot perform reduction 'mean' with string dtype` | `ACTUALIZAR` | Cambiar a `data.mean(numeric_only=True)` en pandas 3.1. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 30 | `print values.median()` (aparece dos veces con sintaxis Python 2 sin paréntesis) | `CORREGIR` | Cambiar a `print(values.median())` para Python 3. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 47 | `outputs=['stream', 'error']`: `UserWarning: Matplotlib is building the font cache using fc-list.` y `KeyboardInterrupt` guardado | `CORREGIR` | Limpiar salidas antiguas y re-ejecutar limpiamente en `ds-312`. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 59 | `age.hist(bins=88, normed=True)` -> en `ds-312`: `AttributeError: Rectangle.set() got an unexpected keyword argument 'normed'` | `ACTUALIZAR` | Reemplazar `normed=True` por `density=True`. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 71 | `age.hist(cumulative=True, bins=88, normed=True)` -> `normed` eliminado en matplotlib 3.x | `ACTUALIZAR` | Reemplazar `normed=True` por `density=True`. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 78 | `return (len(event & space) / float(len(space)))` | `ACTUALIZAR` | Simplificar a `return len(event & space) / len(space)` (división real nativa en Python 3); también `1/float(8267)` en celdas 108/178 y `342 / float(549 + 342)` en celda 176. | media |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 86 | `# Escribe to codigo y respuesta aqui` (celda vacía del Ejercicio 1, mientras la solución está en celdas 175–176) | `ACTUALIZAR` | Corregir errata (`tu código`) y dejar plantilla guiada o tip colapsable sin romper la dinámica de ejercicio. | media |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 93 | `s = np.random.uniform(-1,0,10000)` (sin semilla fija; además en celdas 118, 120, 126, 127, 128 usa `np.random.randn` y `age.sample(n=300)` sin `random_state` / `np.random.default_rng`) | `ACTUALIZAR` | Fijar semilla reproducible (`rng = np.random.default_rng(42)` y `random_state=42` en `age.sample`) para reproducibilidad didáctica. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 94 | `count, bins, ignored = plt.hist(s, 15, normed=True)` -> en `ds-312`: `AttributeError: Rectangle.set() got an unexpected keyword argument 'normed'` | `ACTUALIZAR` | Reemplazar `normed=True` por `density=True`. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 101 | `import math` (import no utilizado) | `ELIMINAR` | Eliminar `import math` sin uso. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 120 | `plt.hist(x, bins=50, normed=True)` -> `normed` eliminado en matplotlib 3.x | `ACTUALIZAR` | Reemplazar `normed=True` por `density=True`. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 163 | `data.cov()` -> en `ds-312`: `ValueError: could not convert string to float: 'Braund, Mr. Owen Harris'` | `ACTUALIZAR` | Cambiar a `data.cov(numeric_only=True)` para pandas 3.1. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 168 | `data.corr()` -> en `ds-312`: `ValueError: could not convert string to float: 'Braund, Mr. Owen Harris'` | `ACTUALIZAR` | Cambiar a `data.corr(numeric_only=True)` para pandas 3.1. | alta |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 178..183 | Celdas 178–182 con `ec=None` (sin ejecutar) y celda 183 `cdf[5730]` sobre `space = np.linspace(1,18000,18000)` | `CORREGIR` | Aclarar indexación (`space[5729] == 5730`) o usar `space = np.arange(0, 18001)` y ejecutar todas las celdas en orden. | media |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | celda 0..183 | Carece de bloque inicial estandarizado (objetivos de aprendizaje, glosario/tips estructurados, datos de autoría preservados). | `ACTUALIZAR` | Añadir encabezado pedagógico (objetivos, requisitos de `train.csv` y `probfunc.png`, glosario) respetando el tono original. | media |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | metadata | `"kernelspec": {"display_name": "Python 3", "name": "python3"}, "language_info": {..., "version": "3.4.1"}` | `ACTUALIZAR` | Actualizar metadata a Python 3.12 (`ds-312`). | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 0 | `<link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.6/css/bootstrap.min.css" ...>` y `<script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.6/js/bootstrap.min.js" ...>` (también clases Bootstrap en celdas 1, 8, 14, 17, 18, 124) | `ACTUALIZAR` | Sustituir dependencias CDN externas de Bootstrap 3.3.6 / FontAwesome 4.6.3 (bloqueadas/no soportadas en JupyterLab) por Markdown nativo / `<details><summary>` para acordeones colapsables. | media |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 15 | `STREAM WARNING`: `RuntimeWarning: Invalid value encountered in percentile` (salida de Python 3.4 / numpy antiguo al describir `NaN` en `Age`). | `ACTUALIZAR` | Re-ejecutar en `ds-312` para regenerar salidas limpias de pandas 3.1. | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 21 | `Podemos usar el argumento "normalize=True" para normalizar los datos` (celda tipo `code` con texto en español sin `#` -> `SyntaxError: invalid syntax`) | `CORREGIR` | Convertir la celda 21 a tipo `markdown`. | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 52, 55 | Celda 52: `del data["Name"]`; Celda 55: `len(data["Name"].unique())` -> en `ds-312`: `KeyError: 'Name'` | `CORREGIR` | Reordenar la celda 55 antes de `del data["Name"]` (celda 52) o consultar otra columna (`data["Cabin"].unique()`) para que la ejecución secuencial funcione. | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 54 | `pandas provee estructuras para el manejo de datos, Series, DataFrames y Panels.` | `ACTUALIZAR` | Actualizar nota indicando que `Panel` fue deprecado y eliminado en pandas 1.0 (manteniendo enfoque en `Series` y `DataFrame`). | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 72 | `### Ejercicio 2` / `Intentemos ahora hace un subset, trayendo los valores para los cuales la edad es mayor a 60 años` (sin celda de código debajo). | `ACTUALIZAR` | Agregar celda de código plantilla para que el estudiante resuelva el ejercicio. | media |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 84 | `pd.crosstab([df.Pclass, df.Sex], df.Survived.astype(bool))` -> en `ds-312`: `AttributeError: 'DataFrame' object has no attribute 'Pclass'` (porque `df` fue redefinido en celdas 77–82). | `CORREGIR` | Reemplazar `df` por `data`: `pd.crosstab([data.Pclass, data.Sex], data.Survived.astype(bool))`. | alta |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | celda 119, 122 | Celda 119: `data.corr()` y Celda 122: `plt.matshow(data.corr())` -> en `ds-312`: `ValueError: could not convert string to float: 'male'` | `ACTUALIZAR` | Cambiar a `data.corr(numeric_only=True)` en celdas 119 y 122 (idealmente añadiendo `plt.colorbar()` y etiquetas de ejes). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | archivo / metadata | Nombre de archivo con espacio antes del punto (`3 .- Sesion 3 ...`) y falta tilde; metadata `"version": "3.4.1"` | `ACTUALIZAR` | Renombrar (en Fase 2) a `3.- Sesión 3 Práctica de Análisis exploratorio.ipynb` y actualizar metadata a Python 3.12 (`ds-312`). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 9 | `start = '2012-02-01 '` y `end = '2012-02-29'` con `days["OrderDateTime"] < end` -> excluye el 29/02/2012 (año bisiesto): devuelve `476` clientes únicos vs `478` en celdas 10 y 12. | `CORREGIR` | Corregir rango a `'2012-02-01'` .. `'2012-03-01'` (excluyente superior) o `<= '2012-02-29 23:59:59'` para consistencia con las celdas 10–12 (`478`). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 14 | `orders["CustomerName"].value_counts().head(15)` -> salida guardada: `KeyError: 'CustomerName'` (`CustomerName` está en `customers`, no en `orders`). | `CORREGIR` | Hacer `merge` con `customers`: `orders.merge(customers, on="CustomerID")["CustomerName"].value_counts().head(15)`. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 15 | `po = productOrders.groupby('CustomerID').aggregate('sum')` -> en `ds-312`: `TypeError: datetime64 type does not support operation 'sum'` | `CORREGIR` | Seleccionar columnas numéricas o usar `numeric_only=True`: `po = productOrders.groupby('CustomerID').sum(numeric_only=True)` (o `['OrderAmount']`). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 16 | `productOrders['revenue'] = productOrders['ProductPrice'] - productOrders['ProductCost']` | `CORREGIR` | Aclarar/corregir métrica: `ProductPrice - ProductCost` es margen unitario (profit unitario), no revenue ni total por `ProductQuantity`. | media |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 17 | `customer_pattern= productOrders[['CustomerID','month','revenue']].groupby(['CustomerID']).apply(lambda v: linregress(v.year, v.value)[0]` -> `SyntaxError: unexpected EOF while parsing`; además faltan `month`, `year`, `value` y `from scipy.stats import linregress`. | `REESCRIBIR` | Reescribir la celda derivando mes/año de `OrderDateTime`, importando `scipy.stats.linregress` y cerrando paréntesis (o planteándola como ejercicio con agrupación mensual real). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 18, 20..26, 28..30 | 11 celdas de código que solo contienen preguntas comentadas (ej. `# ¿Cuáles fueron las ventas totales en cada estado?`, `# ¿Cuál fue la promoción más efectiva por revenue?`) sin implementación ni solución. | `REESCRIBIR` | Completar con ejercicios guiados o soluciones de referencia (usando `customers`, `products`, `promotions`, `orders`) para que `SampleBusiness-Promotions.csv` se utilice realmente. | media |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 33 | `base_url = 'http://www.datasciencetoolkit.org/street2coordinates/'` -> HEAD devuelve HTTP `403` tras redirección a `https://www.datasciencetoolkit.org/...` (servicio discontinuado). | `REESCRIBIR` | Sustituir el API muerto de Data Science Toolkit por una alternativa vigente offline/reproducible (p. ej. parseo/normalización de direcciones o ejemplo con dataset local/Nominatim opcional con manejo de errores y sin dependencia obligatoria de red). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 35 | `import folium` y `map_osm.create_map(path='osm.html')` -> en `ds-312`: `ModuleNotFoundError: No module named 'folium'`; además `.create_map()` fue eliminado en folium >= 0.2 (ahora es `.save()`). | `REESCRIBIR` | Reemplazar con `plotly.express.scatter_map` / `scatter_mapbox` (instalado en `ds-312`: `plotly 7.2.0`) o gráfico estático `matplotlib`, evitando dependencia de `folium` ausente. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 38 | `graffiti.ix[0]` -> en `ds-312`: `AttributeError: 'DataFrame' object has no attribute 'ix'` | `ACTUALIZAR` | Cambiar a `graffiti.iloc[0]`. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 42, 43 | Celda 42: `graffitiXY = graffitiXY.dropna()`; Celda 43: `graffitiXY = graffitiXY.dropna()` (celda duplicada). | `ELIMINAR` | Eliminar la celda 43 duplicada. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 44 | `http://www.kyngchaos.com/software/frameworks` y `conda install gdal` (instrucciones obsoletas para macOS de ~2015). | `ELIMINAR` | Eliminar instrucciones obsoletas de KyngChaos/GDAL. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 45, 48 | `from geometryIO import get_transformPoint, proj4LL` -> en `ds-312`: `ModuleNotFoundError: No module named 'geometryIO'`; celda 48 tiene salida guardada `ImportError: No module named 'osgeo'`. | `REESCRIBIR` | Sustituir `geometryIO` (módulo externo inexistente) por conversión aproximada plana/equirectangular en metros o fórmula Haversine/scipy sobre lat/lon (o `pyproj` si se añade al entorno), sin depender de `osgeo`/`gdal` ni `geometryIO`. | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 46 | `ubwayXYValues = subwayXY.values` seguido de `subwayTree = KDTree(subwayXYValues)` -> typo en variable (`ubwayXYValues` sin `s` inicial provoca `NameError`). | `CORREGIR` | Corregir `ubwayXYValues` a `subwayXYValues = subwayXY.values` (o `subwayXY.to_numpy()`). | alta |
| `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` | celda 47 | `ec=None` (nunca ejecutada); calcula `subwayGraffiti` sin mostrar resultado ni hacer análisis posterior. | `CORREGIR` | Mostrar `subwayGraffiti.sort_values('COUNT', ascending=False).head()` y cruzar con `subway[['OBJECTID', 'NAME', 'LINE']]` para dar cierre al ejercicio. | media |

---

## 3. Paquetes faltantes en `ds-312` vs librerías abandonadas a sustituir

### 3.1 Paquetes ausentes en `ds-312` detectados en imports o apertura de archivos de `sesion4/`

| Paquete / Módulo | Dónde se usa / requiere | Estado en `ds-312` | Clasificación y recomendación |
| --- | --- | --- | --- |
| `tables` (PyTables) | `pd.read_hdf('sesion4/datasets/NYC-311-ServiceRequests.h5')` | No instalado (`ImportError: Import pytables failed.`) | No instalar; el archivo `.h5` es huérfano (ningún notebook lo usa). Si se usara en el futuro, migrar a Parquet (`pyarrow`, ya instalado). |
| `h5py` | Inspección genérica HDF5 (alternativa de lectura) | No instalado (`No module named 'h5py'`) | No requerido si se retira `NYC-311-ServiceRequests.h5`. |
| `folium` | `Sesion 3`, celda 35 (`import folium`) | No instalado (`No module named 'folium'`) | Paquete vigente, pero **ausente en `ds-312`** y con API obsoleta (`create_map`). **Sustituir en notebook por `plotly` 7.2.0** (ya instalado en `ds-312`) para mantener cero instalaciones extra. |
| `geometryIO` | `Sesion 3`, celdas 45 y 48 (`from geometryIO import get_transformPoint, proj4LL`) | No instalado (`No module named 'geometryIO'`) | **Módulo externo artesanal/abandonado** (dependía de `osgeo`/`gdal`). **Sustituir** con cálculo geodésico/Haversine o proyección local en `numpy`/`scipy` puro (o `pyproj` si estuviera disponible). |
| `osgeo` (`gdal`) | `Sesion 3`, celda 44 (`conda install gdal`) y traceback guardado en celda 48 (`No module named 'osgeo'`) | No instalado | **Dependencia pesada innecesaria** para el ejercicio de distancia a 100 m; sustituible con `numpy`/`scipy.spatial.KDTree` con proyección métrica local en NYC. |

### 3.2 APIs obsoletas o rotas en librerías ya instaladas en `ds-312`

- **Python 2 -> 3.12:** `print values.median()` sin paréntesis (`Sesión 1`, celda 30); `from __future__ import division` (`Sesión 1`, celda 16); coerciones `float(...)` innecesarias (`Sesión 1`, celdas 78, 108, 176, 178).
- **pandas 3.1.1:**
  - `DataFrame.ix` eliminado (`Sesion 3`, celda 38: `graffiti.ix[0]` -> usar `.iloc[0]`).
  - `DataFrame.mean()` / `.cov()` / `.corr()` ya no ignoran columnas `str` por defecto (`numeric_only=True` obligatorio en `Sesión 1` celdas 26, 163, 168 y `Sesión 2` celdas 119, 122).
  - `groupby(...).aggregate('sum')` falla cuando el DataFrame incluye columnas `datetime64` (`Sesion 3`, celda 15 -> usar `.sum(numeric_only=True)` o seleccionar columnas numéricas).
  - Mención obsoleta a `pd.Panel` (`Sesión 2`, celda 54).
- **matplotlib 3.11.2:** parámetro `normed=True` eliminado en `hist()` (`Sesión 1`, celdas 59, 71, 94, 120 -> usar `density=True`).
- **Bootstrap 3.3.6 / FontAwesome 4.6.3 vía CDN en Markdown:** (`Sesión 2`, celdas 0, 1, 8, 14, 17, 18, 124) — los `<script>` y `<link>` externos en Markdown no funcionan en JupyterLab moderno.

---

## 4. Propuestas de borrado, movimiento o unificación (solo propuestas)

1. **Borrado de residuales del sistema y checkpoints:**
   - Eliminar `sesion4/.ipynb_checkpoints/` (2 archivos checkpoint desactualizados).
   - Eliminar `sesion4/.DS_Store` y `sesion4/datasets/.DS_Store`.
2. **Borrado de dataset huérfano y artefacto HTML antiguo:**
   - Eliminar `sesion4/datasets/NYC-311-ServiceRequests.h5` (2.44 MB), ya que no es referenciado por ningún notebook del repositorio y requiere `pytables`/`tables` ausente en `ds-312`.
   - Eliminar `sesion4/osm.html`, ya que es un archivo generado por código roto de `folium` 0.1.x con enlaces CDN muertos (`rawgit.com`).
3. **Normalización de nombre de archivo:**
   - Renombrar `sesion4/3 .- Sesion 3 Práctica de Análisis exploratorio.ipynb` a `sesion4/3.- Sesión 3 Práctica de Análisis exploratorio.ipynb` para consistencia con Sesión 1 y Sesión 2.
4. **Clarificación sobre `sesion4/train.csv`:**
   - Mantener `sesion4/train.csv` (60,302 bytes, SHA-256 `4a437fde05fe5264e1701a7387ac6fb75393772ba38bb2c9c566405af5af4bd7`) en `sesion4/` (o unificarlo intencionalmente en Fase 2 solo si se verifica por qué difiere en tamaño de `sesion2/.../train.csv` de 61,194 bytes, evitando romper rutas relativas `pd.read_csv('train.csv')`).

---

## 5. Revisión de datos personales / privacidad (PII)

Se inspeccionaron únicamente nombres de columnas, tipos de dato (`dtypes`), conteos de filas y conteos de nulos:

- **`sesion4/train.csv`** `(891, 12)`: Contiene la columna `Name`, `Sex`, `Age`, `Ticket`, `Fare`, `Cabin`. Corresponde al dataset histórico público de pasajeros del Titanic (1912, competencia Kaggle). No contiene correos, teléfonos, RFC/CURP ni domicilios actuales; riesgo PII bajo/histórico.
- **`sesion4/datasets/SampleBusiness-Customers.csv`** `(500, 3)`: Contiene las columnas `CustomerID`, `CustomerName`, `CustomerState`. Al existir una columna nominativa (`CustomerName`), en Fase 2 debe verificarse que permanezca como dato sintético/ficticio y evitar exponer listados completos innecesarios, aunque no hay teléfonos, correos, direcciones ni identificadores fiscales/financieros.
- **`sesion4/datasets/SampleBusiness-Orders.csv`**, **`SampleBusiness-Products.csv`**, **`SampleBusiness-Promotions.csv`**: Solo IDs numéricos, fechas de orden, cantidades, nombres de producto/promoción y precios/costos. Sin PII.
- **`sesion4/datasets/NYC-GraffitiSightings.csv`** `(14518, 11)`: Datos abiertos municipales (NYC 311) con direcciones de incidentes públicos (`Incident Address Display`), distrito/precinto y coordenadas `X/Y`. Sin nombres de personas, teléfonos ni correos.
- **`sesion4/datasets/NYC-SubwayEntrances.csv`** `(1904, 5)`: Estaciones del metro de NYC (`OBJECTID`, `Shape`, `NAME`, `URL`, `LINE`). Sin PII.
- **`sesion4/datasets/NYC-311-ServiceRequests.h5`**: No pudo inspeccionarse en `ds-312` por ausencia de `tables` (`pytables`) y `h5py` (`ImportError`). Se recomienda su eliminación al ser un archivo huérfano no utilizado.

---

## 6. Dependencias externas (red, servicios, descargas, archivos faltantes)

### 6.1 Servicios / APIs caídos o rotos en código
- **`http://www.datasciencetoolkit.org/street2coordinates/`** (`Sesion 3`, celda 33): Verificado con `HEAD` (timeout 5 s): redirige a `https://www.datasciencetoolkit.org/street2coordinates/345+Chambers+St%2C+New+York%2C+NY+10282` y devuelve **HTTP `403`**. El servicio público de Data Science Toolkit está discontinuado; `urlopen(url)` falla al ejecutar la celda.
- **`http://www.kyngchaos.com/software/frameworks`** (`Sesion 3`, celda 44): Referencia a instaladores macOS antiguos de GDAL (~2015), obsoleta e innecesaria.
- **Módulo faltante `geometryIO`** (`Sesion 3`, celdas 45 y 48): No existe en `sesion4/`, ni en el repositorio, ni en `ds-312`; proviene de tutoriales externos antiguos y dependía de `osgeo`/`gdal`.

### 6.2 CDN externos en HTML / Markdown
- **`sesion4/osm.html`** (generado por celda 35 de `Sesion 3`): Carga Leaflet 0.7.3, jQuery 1.11.1, Bootstrap 3.2.0, FontAwesome 4.1.0, tiles `https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png` y **`https://rawgit.com/...` / `https://rawgithub.com/...`** (servicio `rawgit.com` cerrado/retirado).
- **`Sesión 2`, celda 0**: Carga `maxcdn.bootstrapcdn.com` (Bootstrap 3.3.6 CSS/JS y FontAwesome 4.6.3) mediante `<link>`/`<script>` en Markdown.

### 6.3 Imágenes y enlaces externos en celdas Markdown
- **`Sesión 1`**:
  - Imágenes remotas (`<img>`): celdas 1 (`images-na.ssl-images-amazon.com`), 3 y 10 (`shrineodreams.files.wordpress.com`), 37 (`monografias.com`), 40 (`psychology.nottingham.ac.uk`), 79 (`gmdice.com`), 92, 96, 115 y 169 (`upload.wikimedia.org`), 131 y 172 (`imgs.xkcd.com`), 132 (`dr282zn36sxxg.cloudfront.net`), 159 (`i0.wp.com/www.medical-institution.com`).
  - Imagen local requerida: celda 88 (`./probfunc.png`, presente y válida).
  - Enlaces de referencia: celdas 12 (`kaggle.com/c/titanic`), 45 (`maxwell.ict.griffith.edu.au/sso/biased_variance.pdf`), 89 (`wikipedia.org`), 134 (`mathgoodies.com`), 135 (`youtube.com`), 171 (`tylervigen.com`).
- **`Sesión 2`**:
  - Imágenes remotas (`<img>`): celdas 3 (`icrunchdatanews.com`, `objectplanet.com`), 4 (`garrettgman.github.io`, `image.slidesharecdn.com`).
  - Enlaces de referencia: celdas 4 (`cc.com`), 5 (`pandas.pydata.org`), 51 (`kaggle.com`), 91 y 106 (`pandas.pydata.org` docs antiguos `.html`), 117 (`kdnuggets.com`), 128 (`nbviewer.jupyter.org`).
- **Recomendación:** Durante la Fase 2, validar disponibilidad de imágenes remotas críticas (especialmente las alojadas en blogs personales o dominios universitarios antiguos como `monografias.com`, `psychology.nottingham.ac.uk`, `objectplanet.com`, `medical-institution.com`) o sustituir las rotas por figuras generadas en matplotlib/seaborn o archivos locales en `sesion4/`.

---

## 7. Resumen de reescritura y verificación (Fase 3)

**Estado:** **Hecho / Verificado** (`sesion4` marcada como `reescrito` y `verificado` en `progreso.py`).

### 7.1 Notebooks reescritos y verificados

Los tres cuadernos fueron normalizados a `nbformat` 4.5 con metadata `kernelspec` = `ds-312` (`Python 3.12 (ds-312)`), `language_info.version` = `3.12`, `outputs = []`, `execution_count = None`, rutas portables con `pathlib.Path`, cero rutas absolutas y las 5 secciones pedagógicas obligatorias (Objetivos de la sesión, Tips, Conceptos básicos y complementarios, Glosario y Qué cambió respecto a la versión original):

| Notebook | Celdas finales | `nbformat.validate` | `ruff check` | Ejecución `nbconvert --execute` | Salida verificada |
| --- | ---: | --- | --- | --- | --- |
| `sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` | 194 | OK (0 warnings) | 0 errores | Exit 0 (0 errores) | `/tmp/verif_version01/sesion4/3.- Sesión 1 Probabilidad y Estadística.ipynb` |
| `sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` | 136 | OK (0 warnings) | 0 errores | Exit 0 (0 errores) | `/tmp/verif_version01/sesion4/3.- Sesión 2 Análisis Exploratorio.ipynb` |
| `sesion4/3.- Sesión 3 Práctica de Análisis exploratorio.ipynb` | 56 | OK (0 warnings) | 0 errores | Exit 0 (0 errores) | `/tmp/verif_version01/sesion4/3.- Sesión 3 Práctica de Análisis exploratorio.ipynb` |

- `ruff check sesion4/` global: **0 errores** (`All checks passed!`).
- Sin archivos residuales generados dentro de `sesion4/` tras las ejecuciones.

### 7.2 Cambios numéricos y de comportamiento explicados

1. **`3.- Sesión 1 Probabilidad y Estadística.ipynb`:**
   - Se fijó semilla reproducible `rng = np.random.default_rng(42)` para simulaciones (`uniform`, `standard_normal`) y `rng_tlc = np.random.default_rng(42)` en los bucles de `age.sample(n=300, random_state=rng_tlc)` del Teorema del Límite Central (evitando usar una semilla fija constante dentro del bucle que repetiría la misma muestra, pero manteniendo 100 % de reproducibilidad frente a corridas aleatorias previas sin semilla).
   - En el Ejercicio 2 (decaimiento de C-14), se cambió `space = np.linspace(1, 18000, 18000)` por `space = np.arange(0, 18001)` para alinear el índice `t` con el año `t`: `cdf[5730]` devuelve `0.499985` (en lugar de `0.500046` correspondiente a `space[5730] == 5731`).
   - Se actualizó `sum(pmf).round()` a `pmf.sum().round()` (`1.0`), `normed=True` a `density=True`, `.mean()`/`.cov()`/`.corr()` con `numeric_only=True`, `print(values.median())` y se eliminaron `from __future__ import division`, `import math` sin uso, `%matplotlib inline` y errores/warnings guardados.
2. **`3.- Sesión 2 Análisis Exploratorio.ipynb`:**
   - Se retiraron dependencias CDN externas de Bootstrap 3.3.6 / FontAwesome 4.6.3 (y una etiqueta `</div>` huérfana) sustituyéndolas por Markdown nativo y `<details><summary>`.
   - Se convirtió a `markdown` la celda con texto en español que estaba marcada como `code`, se reordenó `len(data["Name"].unique())` (`891`) antes de `del data["Name"]`, se actualizó la nota sobre `Panel` (eliminado en `pandas` 1.0), se corrigió `df` -> `data` en `pd.crosstab`, se añadió `numeric_only=True` en `data.corr()` y `plt.matshow(...)` con barra de color y etiquetas, y se añadieron plantillas de código guía para Ejercicio 2 y Ejercicio final.
3. **`3.- Sesión 3 Práctica de Análisis exploratorio.ipynb`:**
   - El filtro de febrero de 2012 se corrigió a `< "2012-03-01"` para incluir el 29/02/2012 (año bisiesto), devolviendo **`478` clientes únicos** consistentes con las otras variantes (frente a `476` de la versión original).
   - Se corrigió `KeyError: 'CustomerName'` mediante `orders.merge(customers, on="CustomerID")`, se agregó `numeric_only=True` en `.sum()`, se aclaró `margin_unit` vs. `OrderAmount` (*revenue*) vs. `profit`, se corrigió `linregress` derivando `year`/`month` de `OrderDateTime` y se implementaron las 11 preguntas de negocio utilizando los 4 CSV de `SampleBusiness` (incluyendo `SampleBusiness-Promotions.csv`).
   - Se reemplazó el API discontinuado `datasciencetoolkit.org` (HTTP 403) por `normalize_address` + tabla local offline `NYC_SAMPLE_COORDS`, se sustituyó `folium` (`.create_map()` eliminado y generación de `osm.html`) por `plotly.express.scatter_map`, se cambió `graffiti.ix[0]` a `graffiti.iloc[0]`, y se eliminaron la celda duplicada de `dropna()` y las instrucciones de KyngChaos/GDAL.
   - Se sustituyeron `geometryIO`/`osgeo` por conversión analítica pura en `numpy` (`EPSG:2263` ftUS -> WGS84) + proyección equirectangular local en **metros** respecto al centroide de NYC + `scipy.spatial.KDTree` con radio `r = 100.0` m (en el original, `proj4NY` usaba pies US por lo que `r=100` equivalía a ~30.48 m), corrigiendo `ubwayXYValues` -> `subwayXYValues` y mostrando el Top 10 de estaciones cercanas a reportes abiertos.

### 7.3 Celdas con red o servicios externos / recursos opcionales

- **Ninguna celda requiere conexión a red o servicios externos para ejecutarse:**
  - La celda de geocodificación en `Sesión 3` (`get_location`) opera offline mediante `NYC_SAMPLE_COORDS` tras retirar `datasciencetoolkit.org` (HTTP 403).
  - La celda de mapa interactivo en `Sesión 3` usa `plotly.express.scatter_map` (genera la especificación del gráfico sin fallar offline; únicamente los *tiles* base del mapa en el navegador requieren acceso a internet al visualizarse interactivamente).
  - Las imágenes remotas referenciadas mediante URL en celdas Markdown de `Sesión 1` y `Sesión 2` se mantienen como enlaces pedagógicos originales sin afectar la ejecución del kernel.


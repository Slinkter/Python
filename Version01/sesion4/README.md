# Sesión 4 — Probabilidad, Estadística y Análisis Exploratorio de Datos (EDA)

Conceptos de probabilidad empírica/teórica, distribuciones, estadística descriptiva, análisis exploratorio tabular y práctica geoespacial aplicada en Python 3.12.

## Notebooks

1. [`3.- Sesión 1 Probabilidad y Estadística.ipynb`](3.-%20Sesi%C3%B3n%201%20Probabilidad%20y%20Estad%C3%ADstica.ipynb): probabilidad, PMF/CDF, distribuciones y teorema central del límite sobre `train.csv` y `probfunc.png`.
2. [`3.- Sesión 2 Análisis Exploratorio.ipynb`](3.-%20Sesi%C3%B3n%202%20An%C3%A1lisis%20Exploratorio.ipynb): limpieza, tablas cruzadas y matrices de correlación (`numeric_only=True`) sobre `train.csv` (sin dependencias CDN de Bootstrap).
3. [`3.- Sesión 3 Práctica de Análisis exploratorio.ipynb`](3.-%20Sesi%C3%B3n%203%20Pr%C3%A1ctica%20de%20An%C3%A1lisis%20exploratorio.ipynb): análisis de órdenes comerciales (`SampleBusiness-*.csv`) y proximidad espacial en metros con `scipy.spatial.KDTree` (`NYC-GraffitiSightings.csv` y `NYC-SubwayEntrances.csv`) + mapa con `plotly.express`.

## Datasets

- [`train.csv`](train.csv) (Titanic, 891 × 12, normalizado a LF).
- `datasets/`: `SampleBusiness-Customers.csv` (500 × 3), `SampleBusiness-Orders.csv` (10,000 × 6), `SampleBusiness-Products.csv` (10 × 4), `SampleBusiness-Promotions.csv` (5 × 2), `NYC-GraffitiSightings.csv` (14,518 × 11), `NYC-SubwayEntrances.csv` (1,904 × 5).

## Sustituciones destacadas

- Reemplazado el API discontinuado `datasciencetoolkit.org` por normalización local offline, `folium` por `plotly.express.scatter_map` y `geometryIO`/`osgeo` por conversión analítica `EPSG:2263 -> WGS84` y proyección métrica local.

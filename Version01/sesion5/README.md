# Sesión 5 — Regresión Lineal y Múltiple

Modelado de regresión lineal simple y múltiple sobre datos geográficos europeos (`Cities.csv`) y métricas deportivas (`Players.csv`).

## Notebook

- [`PythonRegression.ipynb`](PythonRegression.ipynb): migrado de Python 2.7 a Python 3.12 (`ds-312`), conservando `np.polyfit` y añadiendo `Pipeline([("scaler", StandardScaler()), ("reg", LinearRegression())])` de `scikit-learn` con `train_test_split(..., random_state=42)`, función `predecir_temperatura(...)` no bloqueante y ejercicios completos sobre `Players.csv`.

## Datasets (canónicos compartidos con Sesión 6)

- [`Cities.csv`](Cities.csv): 213 × 5 (`city`, `country`, `latitude`, `longitude`, `temperature`).
- [`Players.csv`](Players.csv): 595 × 8 (`surname`, `team`, `position`, `minutes`, `shots`, `passes`, `tackles`, `saves`).

*(Los notebooks duplicados `PythonClassification.ipynb` y `PythonClustering.ipynb` se consolidaron en [`sesion6/`](../sesion6/README.md)).*

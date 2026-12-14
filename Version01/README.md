# RPP_DesafioSP

Código de la Clase de **Resolviendo Problemas Públicos por medio de Datos** en el contexto de Desafío San Pedro (`Version01`, modernizado en 2026 para Python 3.12).

## Plan de Estudios
https://docs.google.com/document/d/1KkH3w7X8lh2vmsRU75Bs6Ma8G2A0TJq27TOKFSboOs0/edit#

## Videos de las Clases
https://www.youtube.com/playlist?list=PL00SVJeLbedKtiN59-MBja0154niLMQ2b

---

## Entorno y ejecución (`ds-312`)

El repositorio está estandarizado sobre **Python 3.12 (`ds-312`)**, `nbformat` 4.5, `pathlib.Path` (rutas relativas al notebook), `ruff` y `Pipeline` de `scikit-learn`.

```bash
# Crear o actualizar el entorno desde environment.yml
mamba env create -f environment.yml

# Lanzar JupyterLab en el entorno ds-312
mamba run -n ds-312 jupyter lab
```

### Verificación rápida

```bash
# Linting de notebooks y scripts modernizados
mamba run -n ds-312 ruff check sesion0 sesion1 sesion2 sesion4 sesion5 sesion6 \
  sesion3/01_Cliente_API_Sentimiento.ipynb sesion3/DatabaseConnectors \
  sesion3/NLTK sesion3/scikit-learn sesion3/selenium-dryscrape sesion3/flask/app.py

# Ejecución de un notebook sin escribir salidas dentro del repositorio
mamba run -n ds-312 jupyter nbconvert --to notebook --execute \
  --ExecutePreprocessor.kernel_name=ds-312 --output-dir /tmp/verif_version01 \
  "sesion5/PythonRegression.ipynb"
```

---

## Índice de sesiones (`sesion0`–`sesion6`)

| Sesión | Tema | Notebooks | Guía |
|---|---|---:|---|
| `sesion0` | Dataset de referencia: Mortalidad Materna 2002–2014 (UTF-8) | 0 | [sesion0/README.md](sesion0/README.md) |
| `sesion1` | Introducción a Python 3.12, POO, paquetes y práctica `Encuesta.xlsx` | 4 | [sesion1/README.md](sesion1/README.md) |
| `sesion2` | Scientific Python Stack (`NumPy`, `SciPy`, `Pandas`, `SQL`, `Regex`, Scraping, Kaggle) | 9 | [sesion2/README.md](sesion2/README.md) |
| `sesion3` | APIs Flask, SQLite/MongoDB, NLP (NLTK), Scikit-learn y Selenium 4 | 5 | [sesion3/README.md](sesion3/README.md) |
| `sesion4` | Probabilidad, Estadística, EDA y Análisis Geoespacial (`KDTree`) | 3 | [sesion4/README.md](sesion4/README.md) |
| `sesion5` | Regresión Lineal y Múltiple (`Cities.csv`, `Players.csv`) | 1 | [sesion5/README.md](sesion5/README.md) |
| `sesion6` | Clasificación, Clustering, SVM, Naive Bayes, Ensambles y Redes Neuronales (`MLP`) | 6 | [sesion6/README.md](sesion6/README.md) |

## Documentación de la modernización

- [ADR-001-modernizacion-version01.md](ADR-001-modernizacion-version01.md): registro de decisiones arquitectónicas y editoriales respecto a `master`.
- [DIAGNOSTICO.md](DIAGNOSTICO.md): diagnóstico inicial consolidado de Fases 0 y 1.
- [CHANGELOG.md](CHANGELOG.md): detalle de correcciones, sustituciones, archivos eliminados/movidos, datos sintéticos y celdas opcionales con red/servicios externos.
- [environment.yml](environment.yml): definición reproducible del entorno `ds-312`.

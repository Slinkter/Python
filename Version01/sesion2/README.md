# Sesión 2 — Scientific Python Stack y Fuentes de Datos

Recorrido por el ecosistema científico de Python (`NumPy`, `SciPy`, `Pandas`, `Matplotlib`, `Plotly`), limpieza (*Tidy Data*), expresiones regulares, SQL con SQLite/SQLAlchemy, *web scraping* estático y primer flujo completo de Machine Learning.

## Notebooks (`2.- Scientific Python Stack y Big Data Engineering/`)

1. [`2.- Sesión 1 Scientific Python Stack.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/2.-%20Sesi%C3%B3n%201%20Scientific%20Python%20Stack.ipynb)
2. [`Introducción al ecosistema SciPy.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/Introducci%C3%B3n%20al%20ecosistema%20SciPy.ipynb)
3. [`ResumendeSciPyStack.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/ResumendeSciPyStack.ipynb)
4. [`Fuentes de datos.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/Fuentes%20de%20datos.ipynb)
5. [`Tidy Data.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/Tidy%20Data.ipynb)
6. [`SQL.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/SQL.ipynb)
7. [`Regex.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/Regex.ipynb)
8. [`Web Scraping - BeautifulSoup4.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/Web%20Scraping%20-%20BeautifulSoup4.ipynb)
9. [`Reto Kaggle.ipynb`](2.-%20Scientific%20Python%20Stack%20y%20Big%20Data%20Engineering/Reto%20Kaggle.ipynb)

## Datasets (`data/`) e imágenes (`img/`)

- `data/FL_insurance_sample.csv` (36,634 × 18), `data/Spreadsheet-500000-rows.csv` (500,000 × 9, `ISO-8859-1`), `data/train.csv` (Titanic, 891 × 12, normalizado a LF), `data/data.xls` (5 × 10, formato legacy leído con `xlrd`), `data/veekun-pokedex.sqlite` (172 tablas).
- `img/`: 18 recursos visuales enlazados en los notebooks correspondientes.

## Dependencia de red opcional

- `Fuentes de datos.ipynb` incluye una consulta a la API del Banco Mundial (`api.worldbank.org`) protegida con `try/except` y respaldo sintético offline si no hay conectividad.

## Ejecución en `ds-312`

```bash
mamba run -n ds-312 jupyter lab
```

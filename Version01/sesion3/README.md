# Sesión 3 — APIs, Bases de Datos Documentales, NLP, Scikit-learn y Scraping Dinámico

Integración de servicios web (Flask), persistencia documental, procesamiento de lenguaje natural con NLTK, introducción a `scikit-learn` y automatización con Selenium 4.

## Notebooks y scripts modernizados

1. [`01_Cliente_API_Sentimiento.ipynb`](01_Cliente_API_Sentimiento.ipynb) + [`flask/app.py`](flask/app.py): microservicio local de análisis de sentimiento por léxico bilingüe (reemplaza la URL caída de Heroku) consumido con `app.test_client()` en memoria y ejemplo opcional de `requests.get`.
2. [`DatabaseConnectors/PyMongo.ipynb`](DatabaseConnectors/PyMongo.ipynb): patrón cola documental reproducible offline con `sqlite3` (JSON) + `BeautifulSoup` sobre HTML local, más bloque opcional para MongoDB local (`localhost:27017`).
3. [`NLTK/NLP.ipynb`](NLTK/NLP.ipynb) (autor original: Luciano M. Guasco): tokenización, frecuencias, etiquetado POS, WordNet y clasificación Naive Bayes en NLTK 3.10. Utiliza [`NLTK/data/transcript_sintetico.json`](NLTK/data/transcript_sintetico.json) (**sintético**, semilla `42`) en lugar de `transcript.july`.
4. [`scikit-learn/Chapter 2 - Introduction to Scikit-learn.ipynb`](scikit-learn/Chapter%202%20-%20Introduction%20to%20Scikit-learn.ipynb) (autoría original BSD-3: Gaël Varoquaux, Andreas Müller, Jaques Grobler): migrado a `sklearn.model_selection`, `sklearn.discriminant_analysis` y `Pipeline`.
5. [`selenium-dryscrape/WebScraping_Dinamico_Selenium.ipynb`](selenium-dryscrape/WebScraping_Dinamico_Selenium.ipynb): sustituye `dryscrape` (abandonada) por Selenium 4 + `BeautifulSoup` sobre [`selenium-dryscrape/pagina_ejemplo.html`](selenium-dryscrape/pagina_ejemplo.html) (**sintético**, sin PII).

## Referencia histórica sin modificar

- `django/project_name/`: plantilla histórica `django-starter-template` (`Django 1.10`, Python 2.7/3.4) conservada únicamente como material de lectura de estructura de proyecto. (La copia accidental en `flask/project_name/` fue eliminada).

## Dependencias externas opcionales

- `PyMongo.ipynb`: requiere daemon MongoDB en `localhost:27017` para ejecutar la celda opcional de `pymongo`.
- `WebScraping_Dinamico_Selenium.ipynb`: la automatización headless con Selenium requiere Chrome/ChromeDriver (protegida con `try/except WebDriverException`).
- `NLTK/NLP.ipynb`: requiere corpus de NLTK en `nltk_data` (pre-descargados en el entorno).

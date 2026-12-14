# Diagnóstico Técnico — `sesion2/` (Fase 1, Solo Lectura)

**Entorno de verificación:** `ds-312` (Python 3.12.16, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2, sqlalchemy 2.1.9, openpyxl 3.1.5, beautifulsoup4 4.15.0, requests 2.34.2, nbformat 5.11.1, pyarrow 26.0.1).  
**Fecha de diagnóstico:** 2026-12-13.

---

## 1. Resumen de inventario

En `sesion2/` existen **41 archivos funcionales** (12 notebooks `.ipynb`, 1 script `.py`, 9 datasets/archivos de datos, 18 imágenes en `img/` y 1 archivo `.zip` de ~100 MiB), además de artefactos de sistema/Jupyter:
- `.ipynb_checkpoints` detectados en dos rutas:
  - `sesion2/.ipynb_checkpoints/`: `Untitled-checkpoint.ipynb`, `untitled-checkpoint.py`
  - `sesion2/2.- Scientific Python Stack y Big Data Engineering/.ipynb_checkpoints/`: `workspace-checkpoint.ipynb`, `workspace2-checkpoint.ipynb`, `Introducción al ecosistema SciPy-checkpoint.ipynb`
- `.DS_Store` detectados en `sesion2/.DS_Store` y `sesion2/2.- Scientific Python Stack y Big Data Engineering/.DS_Store`.

### 1.1 Notebooks (`.ipynb`) y Scripts (`.py`)

| Archivo (relativo a `Version01`) | Tamaño (bytes) | SHA-256 | `nbformat` | `nbformat.validate` | Kernel / `language_info.version` | Celdas |
|:---|---:|:---|:---|:---|:---|---:|
| `sesion2/Untitled.ipynb` | 6837 | `091df82bead16567861fff9860febaa0c92f3c4349d53d150db8370dd58acddb` | 4.4 | VALID | `conda-env-miniforge3-mamba314-py` / `3.14.1` | 23 |
| `sesion2/untitled.py` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | N/A | N/A | Script Python vacío | N/A |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | 26425 | `73a26745edbdbcd5de99b8fbdf15fefc9c3c9acad862cb4385edbe799338b53d` | 4.0 | VALID | `python3` / `3.4.1` | 102 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Fuentes de datos.ipynb` | 8501 | `6d37da5ff830e8299956206fd3ba776f1e3935e7b9b8c86ba6ee70e56be38ed7` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 11 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Introducción al ecosistema SciPy.ipynb` | 6850 | `079290971d6d6ac5c775f9c05ab950384ea1248e772b0923863fea3415397ffe` | 4.5 | VALID | `python3` / `3.12.16` | 9 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Regex.ipynb` | 7505 | `80c529461e2685e7ef0b6ebbdbbc95afb2701f5a76f788e1d771b2aacd689581` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 11 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/ResumendeSciPyStack.ipynb` | 5267 | `55a58c24017abd13223a94f8388244fc22a0b0c34d402e098ba4ac3a48f33a46` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 5 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Reto Kaggle.ipynb` | 7854 | `c3369129b30cae99d8fe6cc87f613b721063420dc181988da40e55f26b9f73f6` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 8 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/SQL.ipynb` | 8492 | `7e115efb62ca247f2b52dc2aaf8eb0690a80b672f03e64ece3f4f0298ab414e6` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 12 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Tidy Data.ipynb` | 8893 | `ccae201b5afd06352649c92dbd8a9f0e91e01b7cea3bd7537faa6f74148ad96d` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 12 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Web Scraping - BeautifulSoup4.ipynb` | 9878 | `ec57561cc62a7552b24f590bd75735bb25a76376ae8ff188cd1a8726491a0604` | 4.5 | VALID (`MissingIDFieldWarning`) | `python3` / `3.12` | 11 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace.ipynb` | 9806 | `13f8d130d5fa76e5af08c46f816d8e52487764d546a3d8fd88c25d1ca5738812` | 4.5 | VALID | `python3` / `3.13.13` | 45 |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace2.ipynb` | 89501 | `332eb38173961d417a614061b3342f86b039dca31a845f14d7c2b6dbe77734b7` | 4.5 | VALID | `python3` / `3.13.13` | 28 |

### 1.2 Datasets y archivos comprimidos

| Archivo (relativo a `Version01`) | Tamaño (bytes) | SHA-256 | Estado en `ds-312` | Uso en notebooks de `sesion2/` |
|:---|---:|:---|:---|:---|
| `sesion2/PAGOS_ENERO_2017.xlsx` | 51457 | `7b88134a61bc5c0d8a87b2c020b6c5b45f61aaee771e40c471156bfce79eff0d` | Abre con `openpyxl`/`pandas` (3 hojas: `CONTRATISTAS Y FDOS FED` 18x10, `GTS VARIOS` 443x10, `SERV PERS` 17x10) | **Huérfano** |
| `sesion2/Formato_27_Art._70_contratos_Enero_2017.xlsx` | 12765 | `0a83e1922f281ee52c27e09e418d41d4ae9b06961aae047f18cef7cba4253222` | Abre con `openpyxl`/`pandas` (3 hojas: `Hoja1` 12x20, `Hoja2` 0x0, `Hoja3` 0x0) | **Huérfano** |
| `sesion2/magic.csv` | 24927 | `ab10e73d070b230f0d183f031f7d5f5329d432b58f5372095c497582b0ee3a76` | Abre (48x18) | **Huérfano** |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/FL_insurance_sample.csv` | 4123652 | `8a8b6aa442aa6e28cd46d1809f97706c5a82f0ab59ebe233b0ec54938647261a` | Abre (36634x18) | `2.- Sesión 1...` (celda 63), `workspace.ipynb` (celda 24) |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/data/FL_insurance_sample.csv` | 4123652 | `8a8b6aa442aa6e28cd46d1809f97706c5a82f0ab59ebe233b0ec54938647261a` | **Duplicado idéntico** (mismo SHA-256, 36634x18) | Referenciado en versión del ZIP (`Fuentes de datos.ipynb` celda 11) |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/data/Spreadsheet-500000-rows.csv` | 54232200 | `1ee6b348822f81b773f14e97fdd0886fba9100173fc489fb6da8d5e2ac16cac5` | Falla en UTF-8 (`UnicodeDecodeError` byte `0xae`); abre con `encoding='ISO-8859-1', header=None` (500000x9) | **Huérfano** en carpeta actual (usado en ZIP `Fuentes de datos.ipynb` celda 12) |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/data/veekun-pokedex.sqlite` | 43723776 | `9ec97b98a25afe8ac42f8e54df50c4f560905fb346046f6d20bccc562be8c401` | Abre con `sqlite3` (172 tablas; ej. `abilities`: 248 filas) | **Huérfano** en carpeta actual (usado en ZIP `Fuentes de datos.ipynb` celda 19) |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/data.xls` | 5632 | `5d80745acabd95b826e042e8ec6d72dccc573618b491c0c3d68f3a011b41c971` | **No abre en `ds-312`**: `ImportError` (faltan `python-calamine` y `xlrd >= 2.0.2`); cabecera OLE2 `b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1'` | **Huérfano** |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/hola.csv` | 88 | `b87354d2306a46768408f0490c9d99380476934e445adf5f22221c5c092cded2` | Abre (3x3: `persona`, `saludo`, `despedida`) | **Huérfano** |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/train.csv` | 61194 | `7d118fef8b6ccf7f81111877bc388536f7b1e498a655e3d649d19aaa010e9f6f` | Abre (891x12, Titanic) | `2.- Sesión 1...` (celda 71), `workspace.ipynb` (celda 34) |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering.zip` | 104691116 | `3fd98bba41adac39fe5c7daf77a9ddb884ceefde78f748fd22d1a85f969c9d39` | Válido (30 entradas); **NO es 100% duplicado** (ver §1.4) | Archivo de respaldo original |

> **Nota sobre `pedidos.csv`:** No existe en `sesion2/`. Es únicamente un fallback generado en tiempo de ejecución por `Fuentes de datos.ipynb` (celda 9: `df_pedidos.to_csv(DATA_DIR / "pedidos.csv", index=False)`) solo cuando falla la importación de `pyarrow`/`fastparquet`. En `ds-312` (`pyarrow 26.0.1` instalado), la celda genera `./data_cache/pedidos.parquet` y no crea `pedidos.csv`.

### 1.3 Imágenes en `sesion2/2.- Scientific Python Stack y Big Data Engineering/img/`

| Archivo | Tamaño (bytes) | SHA-256 | Referenciado en carpeta actual | Referenciado en ZIP |
|:---|---:|:---|:---|:---|
| `PostgreSQL-Sample-Database.png` | 164565 | `99d65856aa55e1e86c260176bb4feec976828e3aefa45218ed1e6b7c830eb0e4` | No | `SQL.ipynb` |
| `cartopy.png` | 76966 | `90548c7bbb59075c2d5e3ad6f001c9457f2d42d6b398e59b6e2fd7d83ae83d13` | No | `Introducción al ecosistema SciPy.ipynb` |
| `curso_rigs.jpg` | 144623 | `e064bcbf25b8be16d53aeaed1ccd1f22bd47596c835e122220f50904cf3b7199` | No | `Web Scraping - BeautifulSoup4.ipynb` |
| `cython.png` | 10335 | `2ed77cafd728932145e2dfb1e4b3fdd2d84e11777e89f7d26a29a5fe9cc18113` | No | `Introducción al ecosistema SciPy.ipynb` |
| `dom-tree.png` | 14001 | `a8a1bb20fd64f8d1c3ebf040b3f35a0abd3694c9e6d7f81c6bb7e8377c621eda` | No | `Web Scraping - BeautifulSoup4.ipynb` |
| `html.png` | 50463 | `246f469fbeb044bdd8e0d263c9525acb8e517617d4cc0116fb3755aaa04f19e0` | No | `Web Scraping - BeautifulSoup4.ipynb` |
| `human-computers-1920.jpg` | 74870 | `73eb48ab2bca1a52138e81b43bf8b474a480984f4f775a1dee4def13a67c3b09` | No | `Regex.ipynb` |
| `ipython.png` | 5147 | `6ea94c0988c3d8f5e16dfa4f3c4c89e59888e6bd8ea38a961a85ced4efa55b1b` | No | **No (huérfana)** |
| `jupyter.svg` | 7834 | `1ab0a4f6b0334dc4e63ed0a81a5e38dce88cd25c79dbaf6ce366b3422cce3ac6` | No | **No (huérfana)** |
| `logo-pytables-small.png` | 16712 | `255ee3012a4e3eeb5e6f536a3e4bc0e2c430aca10358fb1d4a2fcf0f1b296e05` | No | `Introducción al ecosistema SciPy.ipynb` |
| `matplotlib.png` | 29706 | `c52546cef5f48fd764baae634de78c84377cd3a92aa40cc0a5175bbe453f7d48` | No | `Introducción al ecosistema SciPy.ipynb` |
| `numpy.svg` | 397577 | `78335a9451ccaf1dbcd96f996b89b7cd24dff8617ee76f140e5dc885d2f0a1eb` | No | `Introducción al ecosistema SciPy.ipynb` |
| `pandas-web.png` | 140950 | `72938ffbcba96a929919d41b4d68ffbf1c9c0e00cd0bc864360804eecceb4f6f` | No | `Fuentes de datos.ipynb` |
| `pydata.png` | 8757 | `28821de449d559f25254a964f0e73a38ec299714a736562ccb2304d4db776119` | No | `Introducción al ecosistema SciPy.ipynb` |
| `scikit-image.png` | 45391 | `7179cb8ae7307bf269768b2ec45d0a5d9ec4624e9db71eaed520cd7307c27c36` | No | `Introducción al ecosistema SciPy.ipynb` |
| `scipy-web.png` | 175767 | `a486aa3d5e25351749f9c0e4ce86ca8be9c581d8b6275ad80096aa71d322fa1c` | No | `Introducción al ecosistema SciPy.ipynb` |
| `scipy_med.png` | 6000 | `ec796b81351581a34102700e326de7a7990f4fcf908f873b3960c37cb4324412` | No | `Introducción al ecosistema SciPy.ipynb` |
| `sympy_logo.png` | 11640 | `210cae17ea4b4a2946b98230021d15954bf129e17b0c33c4bd22a28f80b6f557` | No | `Introducción al ecosistema SciPy.ipynb` |

### 1.4 Comparación `2.- Scientific Python Stack y Big Data Engineering.zip` vs carpeta homónima

- **Coincidencias exactas (21 archivos):** Las 18 imágenes en `img/` + los 3 archivos en `data/` (`FL_insurance_sample.csv`, `Spreadsheet-500000-rows.csv`, `veekun-pokedex.sqlite`) coinciden byte a byte en tamaño, CRC32 y SHA-256.
- **Solo en el ZIP (1 entrada):** `.ipynb_checkpoints/2.- Sesión 1 Scientific Python Stack-checkpoint.ipynb`.
- **Solo en la carpeta (11 archivos):** `.DS_Store`, 3 checkpoints en `.ipynb_checkpoints/`, `FL_insurance_sample.csv` (copia en raíz de la subcarpeta), `ResumendeSciPyStack.ipynb`, `data.xls`, `hola.csv`, `train.csv`, `workspace.ipynb`, `workspace2.ipynb`.
- **Divergencias críticas en los 8 notebooks compartidos (todos difieren en SHA-256, celdas y contenido):**

| Notebook | ZIP (bytes / celdas / outputs) | Carpeta (bytes / celdas / outputs) | Observación |
|:---|:---|:---|:---|
| `2.- Sesión 1 Scientific Python Stack.ipynb` | 150048 / 101 / 57 (SHA `193b5a0d...`) | 26425 / 102 / 0 (SHA `73a26745...`) | Carpeta cambió celda 63 a `FL_insurance_sample.csv` y agregó celda 71 con `pd.DataFrame.from_csv("train.csv")` roto; ZIP tiene outputs originales. |
| `Fuentes de datos.ipynb` | 93003 / 42 / 17 (SHA `9f09b956...`) | 8501 / 11 / 0 (SHA `6d37da5f...`) | Carpeta reemplazó el notebook original (que usaba `FL_insurance_sample.csv`, `Spreadsheet-500000-rows.csv`, `veekun-pokedex.sqlite`, `read_html`). |
| `Introducción al ecosistema SciPy.ipynb` | 766218 / 54 / 26 (SHA `ae9ba3ee...`) | 6850 / 9 / 0 (SHA `07929097...`) | Carpeta recortó el recorrido de 54 celdas (y 10 imágenes en `img/`) a 9 celdas básicas. |
| `Regex.ipynb` | 12482 / 31 / 15 (SHA `dcbccb7c...`) | 7505 / 11 / 0 (SHA `80c52946...`) | Carpeta reemplazó por versión sintética; dejó huérfana `img/human-computers-1920.jpg`. |
| `Reto Kaggle.ipynb` | 6775 / 20 / 0 (SHA `53389472...`) | 7854 / 8 / 0 (SHA `c3369129...`) | ZIP describe el reto Bimbo real; carpeta usa simulación sintética con `RandomForestRegressor`. |
| `SQL.ipynb` | 25689 / 15 / 2 (SHA `fa35d8b9...`) | 8492 / 12 / 0 (SHA `7e115efb...`) | ZIP cubre PostgreSQL + `dvdrental` + `img/PostgreSQL-Sample-Database.png`; carpeta usa `sqlite3` en memoria (`:memory:`). |
| `Tidy Data.ipynb` | 5938 / 9 / 2 (SHA `e77e94a2...`) | 8893 / 12 / 0 (SHA `ccae201b...`) | Carpeta mejora y expande la versión básica del ZIP. |
| `Web Scraping - BeautifulSoup4.ipynb` | 11825 / 32 / 7 (SHA `14285373...`) | 9878 / 11 / 0 (SHA `ec57561c...`) | ZIP usa `nostarch.com` / Hacker News e `img/html.png`, `dom-tree.png`, `curso_rigs.jpg`; carpeta usa HTML simulado offline. |

---

## 2. Tabla de hallazgos

| archivo | celda N | evidencia literal | categoría | propuesta | confianza |
|:---|:---|:---|:---|:---|:---|
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | metadata | `"language_info": {..., "version": "3.4.1"}` | ACTUALIZAR | Normalizar metadata de kernel a `ds-312` (Python `3.12.16`) y `nbformat` 4.5 con IDs de celda. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 4 | `sudo apt-get install python-numpy python-scipy python-matplotlib ipython ipython-notebook python-pandas` | REESCRIBIR | Convertir a markdown o bloque bash (`%%bash` / texto instructivo) y actualizar a `mamba`/`conda` en Python 3.12 (eliminando paquete legacy `ipython-notebook`). | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 11, 14, 16, 18, 21 | `conda update conda`, `conda create -n pythonmty anaconda`, `source activate pythonmty`, `activate pythonmty`, `jupyter notebook` | CORREGIR | Celdas tipo `code` con comandos CLI sin `!` ni `%%bash` (producen `SyntaxError` al ejecutar); mover a markdown o prefijar comandos informativos y reemplazar `source activate` por `conda activate` / `mamba activate`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 12, 24, 25 | `%%cmd` | CORREGIR | Magic `%%cmd` exclusivo de Windows `cmd.exe` (falla en macOS/Linux); convertir a instrucciones multiplataforma o markdown. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 36 | `y = [0, 1, 2, 3, 4]\ny * y` | CORREGIR | Lanza `TypeError: can't multiply sequence by non-int of type 'list'` y rompe "Run All"; envolver en `try/except TypeError` didáctico o explicar en markdown. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 63 | `data = pd.read_csv('FL_insurance_sample.csv')` | CORREGIR | Carga `FL_insurance_sample.csv` y luego en celda 71 sobreescribe `data` con `train.csv`; usar variables separadas (`df_seguros`, `df_titanic`) o mantener consistencia con `train.csv`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 64 | `pandas provee estructuras para el manejo de datos, Series, DataFrames y Panels.` | ACTUALIZAR | Eliminar referencia a `Panels` (eliminado en pandas 1.0). | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 71 | `data = pd.DataFrame.from_csv("train.csv")` | CORREGIR | `DataFrame.from_csv` fue eliminado en pandas 1.0+ (`hasattr(pd.DataFrame, "from_csv") == False` en pandas 3.1.1); sustituir por `pd.read_csv("train.csv")`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 83 | `data.corr()` | CORREGIR | Falla en pandas 3.1.1 sobre `train.csv` con `ValueError: could not convert string to float: 'Braund, Mr. Owen Harris'`; cambiar a `data.corr(numeric_only=True)`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 91 | `### Scatterplots\n\ndata.plot(kind="scatter", ...)` | CORREGIR | Título markdown `### Scatterplots` dentro de celda `code`; separar en celda `markdown` + celda `code`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/2.- Sesión 1 Scientific Python Stack.ipynb` | celda 0..101 | Sin objetivos de aprendizaje, glosario ni referencias actualizadas (`http://conda.pydata.org/docs/`, `Nose`, `Chaco`, `IPython 3`) | ACTUALIZAR | Añadir objetivos, glosario, tips y enlaces vigentes de Conda/Mamba, JupyterLab y `pytest`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Fuentes de datos.ipynb` | metadata / celda 0..10 | `nbformat=4.5` con `missing_id=11` (`MissingIDFieldWarning`) | CORREGIR | Normalizar con `nbformat.validator.normalize(nb)` para generar `id` únicos por celda. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Fuentes de datos.ipynb` | celda 0..10 | Tamaño `8501` bytes (11 celdas) vs versión en ZIP `93003` bytes (42 celdas) | REESCRIBIR | Integrar las prácticas reales del ZIP usando los datasets locales ya presentes (`FL_insurance_sample.csv`, `Spreadsheet-500000-rows.csv` con `ISO-8859-1`, `veekun-pokedex.sqlite`, `img/pandas-web.png`) conservando el enfoque Python 3.12 + `pathlib` + Parquet. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Introducción al ecosistema SciPy.ipynb` | celda 2 | `np.random.seed(42)` | ACTUALIZAR | Migrar a `rng = np.random.default_rng(42)` (generador moderno recomendado en NumPy 2.x). | media |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Introducción al ecosistema SciPy.ipynb` | celda 0..8 | Tamaño `6850` bytes (9 celdas) vs versión en ZIP `766218` bytes (54 celdas) | REESCRIBIR | Recuperar del ZIP el recorrido del ecosistema SciPy (interpolación 2D, `cKDTree`, `Cython`/alternativa vectorizada, imágenes de `img/`), excluyendo paquetes ausentes o sustituyéndolos por equivalentes en `ds-312`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Regex.ipynb` | metadata / celda 0..10 | `nbformat=4.5` con `missing_id=11` (`MissingIDFieldWarning`) | CORREGIR | Normalizar celdas para asignar `id` válidos según esquema 4.5. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Regex.ipynb` | celda 0..10 | Tamaño `7505` bytes (11 celdas) vs versión en ZIP `12482` bytes (31 celdas) | ACTUALIZAR | Enriquecer con `re.compile`, manejo de `None` en `re.search` e `img/human-computers-1920.jpg` del ZIP manteniendo `.str.extract` en Pandas. | media |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/ResumendeSciPyStack.ipynb` | metadata / celda 0..4 | `nbformat=4.5` con `missing_id=5` (`MissingIDFieldWarning`); texto `Fase 2 del curso` | CORREGIR | Normalizar IDs de celdas y alinear nomenclatura de "Fase 2" / "Sesión 2" e integrar resumen acorde al contenido unificado. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Reto Kaggle.ipynb` | metadata / celda 0..7 | `nbformat=4.5` con `missing_id=8` (`MissingIDFieldWarning`); `submission.to_csv("submission.csv", index=False)` (celda 6) | CORREGIR | Normalizar IDs de celdas, guardar `submission.csv` dentro de `Path("./data_cache")` y vincular contexto con `train.csv` (Titanic o Grupo Bimbo según decisión curricular). | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/SQL.ipynb` | metadata / celda 0..11 | `nbformat=4.5` con `missing_id=12` (`MissingIDFieldWarning`); `> [!WARNING]` en celda 5 | ACTUALIZAR | Normalizar IDs, reemplazar alerta GitHub `> [!WARNING]` por formato Markdown compatible con Jupyter y añadir sección práctica usando `data/veekun-pokedex.sqlite` y `sqlalchemy` 2.1. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Tidy Data.ipynb` | metadata / celda 0..11 | `nbformat=4.5` con `missing_id=12` (`MissingIDFieldWarning`) | CORREGIR | Normalizar IDs de celdas; contenido y código son válidos en `ds-312`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/Web Scraping - BeautifulSoup4.ipynb` | metadata / celda 0..10 | `nbformat=4.5` con `missing_id=11` (`MissingIDFieldWarning`) | CORREGIR | Normalizar IDs de celdas y opcionalmente enlazar `img/html.png` y `img/dom-tree.png` del ZIP manteniendo la simulación HTML offline para reproducibilidad. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace.ipynb` | metadata | `"language_info": {..., "version": "3.13.13"}`; 45 celdas con `celda 37..44` vacías | ELIMINAR | Notebook borrador de trabajo personal; eliminar tras confirmar que no aporta contenido nuevo frente a `2.- Sesión 1 Scientific Python Stack.ipynb`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace.ipynb` | celda 24 | `os.chdir(r'C:\Users\LJCR\Documents\GitHub\Datajupyer\Version01\sesion2\2.- Scientific Python Stack y Big Data Engineering')` | CORREGIR | Ruta absoluta de Windows hardcodeada (`FileNotFoundError` en macOS/Linux); eliminar junto con el borrador o sustituir por `pathlib.Path`. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace.ipynb` | celda 36 | `data.rename(columns= nuevo_campos,inplace=true)` | CORREGIR | `NameError` (`true` en minúsculas) y error lógico (`nuevo_campos` es `list`, no `dict` `nuevos_nombres`); relevante solo si no se elimina el borrador. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace2.ipynb` | metadata / celda 20..21 | `"version": "3.13.13"`; `!conda install - conda-forge pint` (celda 20); `import pint` (celda 21) | ELIMINAR | Borrador de pruebas (`ModuleNotFoundError: No module named 'pint'` y flag `-` inválido en conda); eliminar tras revisar celdas 3-4 (`%timeit`) por si se desean en `Introducción al ecosistema SciPy.ipynb`. | alta |
| `sesion2/Untitled.ipynb` | metadata / celda 1..21 | `"name": "conda-env-miniforge3-mamba314-py"`, `"version": "3.14.1"`; `requests.get("http://tienda.mercadolibre.com.mx/nintendo")`; `soup.findAll(...)` | ELIMINAR | Notebook borrador huérfano con scraping directo sin `timeout`/`User-Agent`, parser implícito y `findAll` deprecado desde BS4 4.0.0; eliminar. | alta |
| `sesion2/untitled.py` | archivo | Tamaño `0` bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | ELIMINAR | Archivo vacío sin uso. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/FL_insurance_sample.csv` | archivo | SHA-256 `8a8b6aa442aa6e28cd46d1809f97706c5a82f0ab59ebe233b0ec54938647261a` (idéntico a `data/FL_insurance_sample.csv`) | DATOS | Dataset duplicado en dos rutas dentro de la misma subcarpeta; conservar una sola copia (en `data/`) y ajustar la ruta en notebooks. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/data.xls` | archivo | Cabecera `b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1'`; `ImportError: Install xlrd >= 2.0.2 for xls Excel support` | DATOS | Archivo `.xls` binario legacy huérfano que no abre en `ds-312` sin `xlrd`/`python-calamine`; convertir a `.xlsx`/`.csv` o eliminar si no se usa. | alta |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering/data/Spreadsheet-500000-rows.csv` | archivo | `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xae in position 16: invalid start byte` | DATOS | Codificado en `ISO-8859-1` y sin fila de encabezado (`500000x9`); documentar `encoding='ISO-8859-1', header=None` o recodificar a UTF-8. | alta |
| `sesion2/PAGOS_ENERO_2017.xlsx` | archivo | 3 hojas (`CONTRATISTAS Y FDOS FED`, `GTS VARIOS`, `SERV PERS`), encabezado en fila >0 (`TESORERIA MUNICIPAL DE MONTERREY`, `Unnamed: 1..9`) | DATOS | Dataset huérfano con potencial riesgo PII/financiero (ver §5); evaluar anonimización o eliminación del repositorio docente. | alta |
| `sesion2/Formato_27_Art._70_contratos_Enero_2017.xlsx` | archivo | 3 hojas (`Hoja1` 12x20, `Hoja2` 0x0, `Hoja3` 0x0), `Formato 27 LGT_Art_70_Fr_XXVII` | DATOS | Dataset huérfano de transparencia/contratos (ver §5); evaluar anonimización o eliminación si no se integra a un notebook de limpieza. | media |
| `sesion2/magic.csv` y `sesion2/.../hola.csv` | archivo | `magic.csv` (48x18, precios scraped ML); `hola.csv` (3x3) | DATOS | Datasets huérfanos no referenciados por ningún notebook (ni carpeta ni ZIP); eliminar o integrar explícitamente. | media |
| `sesion2/2.- Scientific Python Stack y Big Data Engineering.zip` | archivo | Tamaño `104691116` bytes; contiene 8 notebooks distintos a la carpeta (766 KB en SciPy, 93 KB en Fuentes) | ELIMINAR | **NO borrar antes de rescatar/fusionar** el contenido pedagógico original de sus 8 notebooks y confirmar destino de `img/`; eliminar solo tras la Fase 2. | alta |
| `sesion2/.ipynb_checkpoints` y `sesion2/.../.ipynb_checkpoints` | directorio | 5 archivos checkpoint y 2 `.DS_Store` | ELIMINAR | Limpiar artefactos locales de Jupyter y macOS. | alta |

---

## 3. Paquetes faltantes en `ds-312` vs librerías abandonadas a sustituir

Verificación directa mediante `importlib.import_module` en `ds-312` sobre los paquetes importados o mencionados en `sesion2/` (carpeta + ZIP):

| Paquete | Dónde aparece | Estado en `ds-312` | Clasificación y acción sugerida |
|:---|:---|:---|:---|
| `pint` | `workspace2.ipynb` (c. 21), ZIP `SciPy` (c. 23, 40) | **Faltante** (`ModuleNotFoundError`) | Opcional; sustituir ejemplo de conversión de unidades por `scipy.constants` puro o instalar `pint` si se conserva. |
| `xlrd` | `data.xls` (motor Excel `.xls`), ZIP `Fuentes` (c. 1, 10) | **Faltante** (`ModuleNotFoundError`) | Solo necesario para `.xls` binarios legacy; preferible convertir `data.xls` a `.xlsx`/`.csv` (`openpyxl` 3.1.5 ya está instalado). |
| `lxml` | `Web Scraping` ZIP (c. 6, 25: `BeautifulSoup(..., "lxml")`), ZIP `Fuentes` (c. 1) | **Faltante** (`FeatureNotFound` en BS4 y falla en `pd.read_html`) | **Relevante**: `pd.read_html()` y BS4 con `"lxml"` requieren `lxml` o `html5lib`; sustituir por `"html.parser"` en BS4 o instalar `lxml` en `ds-312` si se usa `pd.read_html`. |
| `html5lib` | ZIP `Fuentes de datos.ipynb` (c. 1) | **Faltante** (`ModuleNotFoundError`) | Mismo caso que `lxml` (fallback de `pd.read_html`). |
| `psycopg2` | ZIP `SQL.ipynb` (c. 1, 2), ZIP `Fuentes` (c. 18), ZIP `Web Scraping` (c. 1) | **Faltante** (`ModuleNotFoundError`) | Requiere servidor PostgreSQL externo (`192.168.99.100:32768`); sustituir por `sqlite3` (stdlib) + `sqlalchemy` 2.1.9 con `veekun-pokedex.sqlite`. |
| `bokeh` | ZIP `SciPy` (c. 38, 39) | **Faltante** (`ModuleNotFoundError`) | Sustituir ejemplo interactivo por `plotly` 7.2.0 (ya instalado en `ds-312`) o `matplotlib`/`seaborn`. |
| `Cython` | ZIP `SciPy` (c. 41, 43: `%%cython`) | **Faltante** (`ModuleNotFoundError`) | Requiere compilador C; sustituir demo de rendimiento por vectorización NumPy vs bucle Python (como en `workspace2.ipynb`). |
| `shapely`, `descartes` | ZIP `SciPy` (c. 38, 46, 47, 48) | **Faltante** (`ModuleNotFoundError`) | **`descartes` está abandonado** (incompatible con Shapely 2.x / Matplotlib moderno); eliminar celda o no depender de `descartes`. |
| `h5py`, `tables` (PyTables) | ZIP `Fuentes` (c. 17: `pd.read_hdf`), ZIP `SciPy` (c. 40, 49) | **Faltante** (`ModuleNotFoundError`) | `foo.h5` ni siquiera existe; sustituir por `pyarrow` 26.0.1 / Parquet (`pd.read_parquet` / `to_parquet`). |
| `scrapy`, `selenium`, `playwright` | `Web Scraping` (mención en tabla c. 5), ZIP `Fuentes` (c. 1) | **Faltante** (`ModuleNotFoundError`) | Solo mención conceptual comparativa; no se ejecutan en clase. |
| `pattern` | ZIP `Web Scraping` (c. 30) | **Faltante** (`ModuleNotFoundError`) | **Librería abandonada** (originalmente Python 2 / sin mantenimiento activo); eliminar referencia. |
| `six` (`six.moves.cStringIO`) | ZIP `SciPy` (c. 39) | Instalado (`1.17.0`) | **Legacy Python 2/3**: sustituir `from six.moves import cStringIO as StringIO` por `from io import StringIO`. |
| `fastparquet` | `Fuentes de datos.ipynb` (c. 9, fallback) | **Faltante** (`ModuleNotFoundError`) | No necesario: `pyarrow` (`26.0.1`) está instalado y cubierto por `pd.read_parquet` / `to_parquet`. |
| `blaze`, `odo`, `theano`, `nose`, `chaco`, `mayavi` | Texto en `2.- Sesión 1` (c. 1) y ZIP `SciPy` (c. 40, 41) | No instalados | **Librerías abandonadas o descontinuadas** (`blaze`, `odo`, `theano`, `nose`); actualizar referencias textuales a `dask`, `pytorch`/`jax`, `pytest`, `plotly`. |

---

## 4. Propuestas de borrado, movimiento o unificación (solo propuestas)

1. **Rescate y unificación antes de borrar el ZIP:**
   - Fusionar lo mejor de los notebooks originales dentro de `2.- Scientific Python Stack y Big Data Engineering.zip` (ejemplos con los datasets locales, imágenes en `img/` y explicaciones) con la estructura pedagógica moderna de los notebooks de la carpeta actual (objetivos, Python 3.12, `pathlib`, Parquet, simulación offline).
   - Una vez consolidados los notebooks, **eliminar** `sesion2/2.- Scientific Python Stack y Big Data Engineering.zip` (~104.7 MB) para liberar espacio del repositorio.
2. **Eliminación de borradores y archivos basura:**
   - Eliminar `sesion2/Untitled.ipynb`, `sesion2/untitled.py` (0 bytes), `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace.ipynb` y `sesion2/2.- Scientific Python Stack y Big Data Engineering/workspace2.ipynb`.
   - Eliminar carpetas `.ipynb_checkpoints/` y archivos `.DS_Store`.
3. **Deduplicación y limpieza de datasets e imágenes:**
   - Eliminar la copia duplicada `sesion2/2.- Scientific Python Stack y Big Data Engineering/FL_insurance_sample.csv` y conservar únicamente `sesion2/2.- Scientific Python Stack y Big Data Engineering/data/FL_insurance_sample.csv` (mismo SHA-256 `8a8b6aa442aa6e28cd46d1809f97706c5a82f0ab59ebe233b0ec54938647261a`).
   - Revisar `sesion2/2.- Scientific Python Stack y Big Data Engineering/train.csv` (SHA-256 `7d118fef8b6ccf7f81111877bc388536f7b1e498a655e3d649d19aaa010e9f6f`) frente a `sesion4/` en la fase de consolidación del curso para evitar copias duplicadas o centralizar en `data/` de cada sesión.
   - Resolver huérfanos: `hola.csv`, `magic.csv`, `data.xls` (convertir a `.xlsx` o eliminar) y los dos archivos `.xlsx` de la raíz de `sesion2/` (ver §5).
   - Limpiar `img/ipython.png` y `img/jupyter.svg` si no se reincorporan en `2.- Sesión 1 Scientific Python Stack.ipynb` (actualmente huérfanas tanto en carpeta como en ZIP), y re-enlazar las 16 imágenes restantes en los notebooks correspondientes.

---

## 5. Revisión de datos personales / privacidad (PII)

Se inspeccionaron únicamente nombres de hojas, columnas, `dtypes`, conteo de filas y nulos (sin leer ni imprimir valores de registros personales):

1. **`sesion2/PAGOS_ENERO_2017.xlsx`** (51,457 bytes, SHA-256 `7b88134a61bc5c0d8a87b2c020b6c5b45f61aaee771e40c471156bfce79eff0d`):
   - Hojas: `CONTRATISTAS Y FDOS FED` (18 filas x 10 cols), `GTS VARIOS` (443 filas x 10 cols), `SERV PERS` (17 filas x 10 cols).
   - Encabezados detectados por `pd.read_excel`: `'TESORERIA MUNICIPAL DE MONTERREY'`, `'Unnamed: 1'`..`'Unnamed: 9'` (el archivo tiene filas de título institucional antes de la cabecera tabular).
   - **Evaluación de riesgo PII:** **ALTO / MEDIO-ALTO**. Corresponde a pagos reales de la Tesorería Municipal de Monterrey (incluyendo hojas de contratistas y servicios personales `SERV PERS`), por lo que puede contener nombres de personas físicas/beneficiarios, conceptos de pago, referencias de pólizas/cheques o datos fiscales. Al ser además un archivo **huérfano** no utilizado por ningún notebook, se recomienda **eliminarlo o reemplazarlo por datos sintéticos/anonimizados**.
2. **`sesion2/Formato_27_Art._70_contratos_Enero_2017.xlsx`** (12,765 bytes, SHA-256 `0a83e1922f281ee52c27e09e418d41d4ae9b06961aae047f18cef7cba4253222`):
   - Hojas: `Hoja1` (12 filas x 20 cols), `Hoja2` (0x0), `Hoja3` (0x0).
   - Encabezado detectado: `'Formato 27 LGT_Art_70_Fr_XXVII         '`, `'Unnamed: 1'`..`'Unnamed: 19'`.
   - **Evaluación de riesgo PII:** **MEDIO**. Formato oficial de transparencia (Art. 70 Fr. XXVII LGT sobre concesiones/contratos/convenios), que suele incluir razones sociales o nombres de personas físicas contratistas y responsables. También es **huérfano**; se recomienda **evaluar eliminación o anonimización** si se desea usar como ejemplo de limpieza de Excel multi-cabecera.
3. **Otros datasets (`train.csv`, `Spreadsheet-500000-rows.csv`, `FL_insurance_sample.csv`, `magic.csv`, `hola.csv`, `veekun-pokedex.sqlite`):**
   - `train.csv` es el dataset público histórico del Titanic (Kaggle); `FL_insurance_sample.csv` contiene pólizas de muestra sin nombres de personas; `Spreadsheet-500000-rows.csv` es un dataset sintético/benchmark de órdenes comerciales; `magic.csv` son precios de productos scraped; `veekun-pokedex.sqlite` es base de datos de videojuegos (Pokémon). Riesgo PII bajo o nulo.

---

## 6. Dependencias externas (red, servicios, descargas, archivos faltantes)

1. **Dependencias de red detectadas estáticamente:**
   - `sesion2/2.- Scientific Python Stack y Big Data Engineering/Fuentes de datos.ipynb` (celda 4): consulta HTTP `http://api.worldbank.org/v2/country/USA;MEX;CAN/indicator/NY.GDP.PCAP.CD?date=2018:2022&format=json` (protegida con `try/except`, pero requiere red para mostrar resultados reales).
   - `sesion2/Untitled.ipynb` (celdas 1, 3, 6): `requests.get("http://tienda.mercadolibre.com.mx/nintendo")`, `requests.get('http://www.mercadolibre.com.mx/nintendo')` y `requests.get("https://es.wikipedia.org/wiki/Anexo:Consolas_de_Nintendo")` sin `timeout` ni `User-Agent` (riesgo de bloqueo HTTP 403 / anti-bot).
   - En los notebooks originales del **ZIP** (si se restauran):
     - `Fuentes de datos.ipynb` (celdas 16, 22): `https://api.github.com/repos/pydata/pandas/issues?per_page=5` y `https://simple.wikipedia.org/wiki/List_of_countries_by_population_density`.
     - `Web Scraping - BeautifulSoup4.ipynb` (celdas 6, 25): `http://nostarch.com` y `https://news.ycombinator.com/news`.
     - `Reto Kaggle.ipynb` (celdas 0, 4): carga imágenes remotas desde `kaggle.com` y `kaggle2.blob.core.windows.net`.
2. **Servicios de infraestructura externos (en ZIP):**
   - `SQL.ipynb` (celda 2) y `Fuentes de datos.ipynb` (celda 18) en el ZIP intentan conectarse a un servidor PostgreSQL en Docker local (`host="192.168.99.100", port="32768", dbname="dvdrental"`), correspondiente a Docker Toolbox legacy, inexistente en `ds-312`.
3. **Archivos faltantes referenciados en código:**
   - En carpeta actual: ninguno faltante en disco (`FL_insurance_sample.csv` y `train.csv` están en la misma subcarpeta que `2.- Sesión 1...`, aunque `FL_insurance_sample.csv` está duplicado con `data/FL_insurance_sample.csv`); `pedidos.csv` / `pedidos.parquet` son salidas generadas en `./data_cache/` por `Fuentes de datos.ipynb`.
   - En notebooks originales del **ZIP**: `data/FL_insurance_sample.xlsx` (celda 15 de `Fuentes de datos.ipynb`) y `foo.h5` (celda 17 de `Fuentes de datos.ipynb`) **no existen** en `sesion2/`, y `data/nostarch_lista.csv` (celda 23 de `Web Scraping`) se esperaba como salida generada.
4. **Enlaces web históricos / potencialmente obsoletos en Markdown:**
   - `http://conda.pydata.org/docs/...`, `https://www.continuum.io/downloads`, `http://kitematic.com/`, `http://www.clips.ua.ac.be/pages/pattern`, `http://scikits.appspot.com/scikits`, `http://scipy2016.scipy.org/...`, `http://ggplot.yhathq.com/`, `http://www.ibm.com/developerworks/...`.


---

## 7. Resumen de reescritura y verificación (Fase 3)

**Fecha de verificación:** 2026-12-14  
**Entorno:** `ds-312` (Python 3.12.16, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, plotly 7.2.0, sqlalchemy 2.1.9, xlrd 2.0.2, lxml 6.2.1, pyarrow 26.0.1, nbformat 5.11.1, ruff 0.17.7).

### 7.1 Notebooks reescritos, validados y ejecutados (9/9)

Todos los notebooks de `sesion2/2.- Scientific Python Stack y Big Data Engineering/` fueron normalizados a `nbformat` 4.5 (con `id` únicos por celda), metadatos de kernel `ds-312` (`Python 3.12 (ds-312)`), `outputs = []`, `execution_count = None`, permisos `0644`, rutas relativas con `pathlib.Path` y las 5 secciones pedagógicas obligatorias (Objetivos de la sesión, Tips, Conceptos básicos y complementarios, Glosario y Qué cambió respecto a la versión original):

| Notebook | Celdas | Salida verificada en `/tmp/verif_version01/sesion2/` | `nbformat.validate` | `ruff check` | Estado |
|:---|---:|:---|:---|:---|:---|
| `2.- Sesión 1 Scientific Python Stack.ipynb` | 79 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `Introducción al ecosistema SciPy.ipynb` | 22 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `ResumendeSciPyStack.ipynb` | 5 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `Fuentes de datos.ipynb` | 15 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `Tidy Data.ipynb` | 12 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `SQL.ipynb` | 14 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `Regex.ipynb` | 12 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `Web Scraping - BeautifulSoup4.ipynb` | 12 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |
| `Reto Kaggle.ipynb` | 8 | Ejecución completa sin errores (`errors=0`) | Válido | 0 errores | Hecho |

### 7.2 Cambios principales, librerías sustituidas y cambios numéricos

1. **`2.- Sesión 1 Scientific Python Stack.ipynb`**:
   - Comandos CLI (`sudo apt-get`, `conda ...`, `source activate`, `jupyter notebook`) y `%%cmd` convertidos a Markdown actualizado (`mamba`/`conda` en Python 3.12, `jupyter lab`).
   - `y * y` entre listas envuelto en `try/except TypeError`.
   - Carga separada de `Path("data/FL_insurance_sample.csv")` (`df_seguros`) y `Path("data/train.csv")` (`df_titanic`) con `pd.read_csv(...)` (sustituyendo el eliminado `pd.DataFrame.from_csv`), `.corr(numeric_only=True)`, eliminación de `Panels` y `%matplotlib inline`, y separación de `### Scatterplots` en Markdown + código.
   - Imputación de edad con `age.mean()` (`29.6991...`) en lugar de `29.69` truncado.
2. **`Introducción al ecosistema SciPy.ipynb`**:
   - Fusionado con el recorrido original del ZIP: comparativa vectorización NumPy vs comprensión Python (`time.perf_counter()`), polinomios, `scipy.constants` (sin `pint`), interpolación 1D (`CubicSpline`) y 2D (`RectBivariateSpline`), `scipy.spatial.cKDTree`, `scipy.stats`, `scipy.optimize`, e imágenes de `img/`.
   - Sustitución de `bokeh` + `six.moves.cStringIO` por `plotly.express` + `io.StringIO`; eliminados `%%cython`, `descartes`, `pint`, `six`.
   - Migración a `rng = np.random.default_rng(42)` (cambia valores puntuales de la muestra simulada t-test y coordenadas de `cKDTree` manteniendo las mismas conclusiones estadísticas y asignación idéntica).
3. **`ResumendeSciPyStack.ipynb`**:
   - Nomenclatura alineada a **Sesión 2**, mapa conceptual completo de los 8 notebooks, mini-pipeline integrador con Regex + `melt` + `numpy` (`Crecimiento agregado 2025 -> 2026: 25.22%`).
4. **`Fuentes de datos.ipynb`**:
   - Fusionado con prácticas reales del ZIP: `FL_insurance_sample.csv` (`36,634 x 18`), `Spreadsheet-500000-rows.csv` (`encoding="ISO-8859-1"`, `header=None`, `nrows=5000` para agilidad), `data.xls` (`engine="xlrd"` con captura explícita de `Pandas4Warning` de deprecación y conversión a `.xlsx` en `tempfile.TemporaryDirectory()`), `veekun-pokedex.sqlite`, `pd.read_html` sobre HTML en memoria, `pd.json_normalize()` y Parquet en `tempfile.TemporaryDirectory()` (sin crear `data_cache/` en el repo).
5. **`Tidy Data.ipynb`** y **`Regex.ipynb`**:
   - Normalizados a `nbformat` 4.5, sin imports sin uso; `Regex.ipynb` incorpora `img/human-computers-1920.jpg`, `re.compile()`, anclas `^`/`$` y manejo seguro de `None` en `re.search()`.
6. **`SQL.ipynb`**:
   - Alerta `> [!WARNING]` reemplazada por Markdown estándar; se integran consultas reales sobre `Path("data/veekun-pokedex.sqlite")` con `sqlite3` y `sqlalchemy` 2.1 (`create_engine`, `text()`, `:min_height`), referenciando `img/PostgreSQL-Sample-Database.png` como esquema conceptual sin requerir Docker/PostgreSQL legacy.
7. **`Web Scraping - BeautifulSoup4.ipynb`**:
   - Incorpora `img/html.png` y `img/dom-tree.png`, usa `BeautifulSoup(..., "lxml")` y `"html.parser"` en modo 100% offline con HTML en memoria.
8. **`Reto Kaggle.ipynb`**:
   - Usa el dataset real `Path("data/train.csv")` (Titanic) con `train_test_split(..., stratify=..., random_state=42)`, `StratifiedKFold`, `ColumnTransformer` + `Pipeline` (`SimpleImputer`, `StandardScaler`, `OneHotEncoder`, `RandomForestClassifier(n_estimators=200, max_depth=6, random_state=42)`), obteniendo `Accuracy CV: 0.8146 +/- 0.0279`, `Accuracy validación local: 0.8182` y `ROC-AUC: 0.8639`, verificando `submission.csv` (`179` filas, `0` nulos) en `tempfile.TemporaryDirectory()`.

### 7.3 Celdas con dependencias externas / red
- `Fuentes de datos.ipynb` (celda 10): consulta HTTP a `https://api.worldbank.org/v2/country/USA;MEX;CAN/indicator/NY.GDP.PCAP.CD?date=2018:2022&format=json`. Protegida con `try/except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError, IndexError, ValueError)` y respaldo sintético documentado; durante la verificación en limpio se activó el respaldo offline por timeout de lectura sin errores.
- Ningún notebook requiere servidor PostgreSQL/MongoDB ni navegador headless externo.

**Estado final Fase 3 (`sesion2/`):** **HECHO / VERIFICADO**.

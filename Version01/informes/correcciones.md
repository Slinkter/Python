# Informe de Correcciones — Version01 (`modernizacion-2026`)

Contexto de referencia: [ADR-001-modernizacion-version01.md](../ADR-001-modernizacion-version01.md) y [CORRECCIONES.md](../CORRECCIONES.md).  
Rama: `modernizacion-2026` · Entorno: `ds-312` (`Python 3.12.16`) · Sin `git commit` ni `git push`.

---

## 1. Resumen (Hecho / No hecho / No verificado)

| Punto | Estado | Resultado verificado |
|---|---|---|
| **C1. Dependencias (`environment.yml`)** | **Hecho** | Añadidas `beautifulsoup4=4.15.0` y `nbformat=5.11.1`; los 16 imports de terceros en los 35 archivos `.ipynb`/`.py` (fuera de `sesion3/django`) están cubiertos. |
| **C2. Rutas locales** | **Hecho** | Convertidos los enlaces `file://...` a rutas relativas en los 14 `.md` y sanitizadas menciones en prosa; la búsqueda global del prefijo local de macOS (excluyendo `CORRECCIONES.md` y `.ruff_cache`) devuelve 0 coincidencias; 75/75 enlaces relativos validados. |
| **C3. Versiones fijadas (`ds-312`)** | **Hecho** | Fijadas las 33 dependencias de [`environment.yml`](../environment.yml) con la versión exacta de `mamba list -n ds-312`, sin actualizar paquetes. |
| **C4. Estructura del profesor (3 notebooks)** | **Hecho** | Recuperadas división en celdas, títulos y orden original desde `a52d8ec` en `1. Sesión-1.ipynb` (`109` celdas), `1. Sesión-3.ipynb` (`135` celdas) y `NLP.ipynb` (`91` celdas), conservando correcciones Python 3.12, 5 secciones pedagógicas y 0 PII/salidas/rutas locales. |
| **C5. Lint (`progreso.py` y global)** | **Hecho** | Añadido `# noqa: BLE001` documentado en [`progreso.py`](../progreso.py); `ruff check . --extend-exclude sesion3/django` pasa con **0 errores** (`All checks passed!`). |
| **Cierre (`nbformat` + `nbconvert` 28/28)** | **Hecho** | `nbformat.validate` (warnings como error) y `jupyter nbconvert --execute` exit `0` en **28/28** notebooks activos hacia `/tmp/verif_correcciones/`. |
| **Fuera de alcance** | **No hecho (intencional)** | Historial previo de `master`, GitHub Actions, y reubicación de `PROMPT_*` / `progreso.py` / `informes/` (quedan a decisión de la persona). |
| **Opcional / no verificado offline** | **Verificado con fallback** | En ejecución sin fallo: `api.worldbank.org` en `sesion2/Fuentes de datos.ipynb` (respaldo sintético), daemon MongoDB opcional en `PyMongo.ipynb`, servidor HTTP Flask externo en `01_Cliente_API_Sentimiento.ipynb`. |

---

## 2. Evidencia de comandos y salidas verificadas

- **C1 + C3 (imports y versiones fijadas):**
  - 16 imports de terceros detectados: `bs4, flask, ipywidgets, matplotlib, nbformat, nltk, numpy, pandas, plotly, pymongo, requests, scipy, seaborn, selenium, sklearn, sqlalchemy`.
  - 33/33 dependencias de [`environment.yml`](../environment.yml) con versión fijada coinciden exactamente con `mamba list -n ds-312`.
- **C2 (cero rutas absolutas de usuario y enlaces relativos válidos):**
  - `grep` del prefijo absoluto de usuario (excluyendo `CORRECCIONES.md` y `.ruff_cache`) → salida vacía (0 coincidencias).
  - Verificación programática de enlaces Markdown relativos en `.md` (excluyendo `sesion3/django`): `75` enlaces verificados, `0` rotos.
- **C5 (`ruff`):**
  - `mamba run -n ds-312 ruff check . --extend-exclude sesion3/django` → `All checks passed!`.
- **Cierre (`nbformat.validate` + `nbconvert --execute`):**
  - `28/28` notebooks validados y ejecutados sin errores en `362.5s` hacia `/tmp/verif_correcciones/`.

---

## 3. Trazabilidad completa C4 (original `a52d8ec` vs versión restaurada)


### Tabla de trazabilidad C4 — `sesion1/intro/1. Sesión-1.ipynb`

Cobertura completa de las 103 celdas originales (`O[0]`..`O[102]`) frente a la versión modernizada con estructura recuperada (`N[0]`..`N[108]`).

| Celda original | Tipo / Título o inicio | Equivalente nuevo | Notas (conservada / corregida / convertida / omitida y por qué) |
| :--- | :--- | :--- | :--- |
| `O[0]` | `markdown` — # ¡Bienvenidos a la primera sesión del programa de Data Science! | N[0] (markdown) | Conservada portada original con atribución clara del autor original. |
| `— (Nueva)` | `markdown/code` — ## Objetivos de la sesión | N[1] (markdown) | Sección pedagógica agregada tras la portada original. |
| `— (Nueva)` | `markdown/code` — ## Conceptos básicos y complementarios | N[2] (markdown) | Sección pedagógica agregada tras Objetivos de la sesión. |
| `O[1]` | `markdown` — ## Github | N[3] (markdown) | Conservada tal cual. |
| `O[2]` | `markdown` — Encuentra el repo en: ... | N[4] (markdown) | Conservada con formato de enlaces Markdown. |
| `O[3]` | `markdown` — ## Anaconda (Open Source modern analytics platform) | N[5] (markdown) | Conservado título y contenido original, actualizado a Anaconda / Miniforge. |
| `O[4]` | `markdown` — ### Instalación de Anaconda | N[6] (markdown) | Conservada estructura de instalación con enlaces vigentes. |
| `O[5]` | `code` — conda update conda / conda update anaconda (code) | N[7] (markdown) | Convertida de celda code CLI a Markdown con bloque bash moderno y Tip. |
| `O[6]` | `markdown` — ### Virtual evironment | N[8] (markdown) | Conservada (corregida errata tipográfica 'evironment' -> 'environment' y enlace actualizado). |
| `O[7]` | `markdown` — ### Crear el entorno para el bootcamp | N[9] (markdown) | Conservada tal cual. |
| `O[8]` | `code` — conda create -n programads anaconda (code) | N[10] (markdown) | Convertida de celda code CLI a Markdown con bloque bash para Python 3.12 / entorno ds-312. |
| `O[9]` | `markdown` — ### Activar el entorno | N[11] (markdown) | Conservada tal cual. |
| `O[10]` | `markdown` — #### Linux, OS X: | N[12] (markdown) | Conservada tal cual. |
| `O[11]` | `code` — source activate programads (code) | N[13] (markdown) | Convertida de celda code CLI a Markdown con bloque bash moderno. |
| `O[12]` | `markdown` — #### Windows | N[14] (markdown) | Conservada tal cual. |
| `O[13]` | `code` — activate programads (code) | N[15] (markdown) | Convertida de celda code CLI a Markdown con bloque bash moderno. |
| `O[14]` | `markdown` — ## IPython 3 (jupyter) | N[16] (markdown) | Conservado título y contenido original, actualizado a Jupyter / JupyterLab. |
| `O[15]` | `code` — # Iniciar notebook / jupyter notebook (code) | N[17] (markdown) | Convertida de celda code CLI a Markdown con bloque bash para JupyterLab y Jupyter Notebook. |
| `O[16]` | `markdown` — Jupyter es una aplicación web... | N[18] (markdown) | Conservada tal cual. |
| `O[17]` | `markdown` — - Es una herramienta importante para lograr investigación reproducible... | N[19] (markdown) | Conservada tal cual. |
| `O[18]` | `markdown` — ### Ejemplo Markdown | N[20] (markdown) | Conservada con enlace actualizado a la documentación oficial de Jupyter. |
| `O[19]` | `markdown` — ### Ejemplo LaTeX | N[21] (markdown) | Conservada fórmula LaTeX y enlace. |
| `O[20]` | `markdown` — ## Programación en Python | N[22] (markdown) | Conservada; corregida ortografía y actualizada la versión a Python 3.12. |
| `O[21]` | `markdown` — ### ¿Por qué Python para la ciencia de datos? | N[23] (markdown) | Conservada con cita completa; reemplazado carácter de control '\x95' por viñeta Markdown. |
| `O[22]` | `markdown` — ### Filosofía de Python | N[24] (markdown) | Conservada tal cual. |
| `O[23]` | `code` — import pandas as pd / import numpy as np (code) | Omitida | Omitida por imports sin uso (ruff F401); pandas y numpy se utilizan a partir de la práctica correspondiente y sesiones posteriores. |
| `O[24]` | `code` — import this | N[25] (code) | Conservada; se usa `this.__name__` para evitar alerta de import sin uso en ruff (F401). |
| `O[25]` | `markdown` — ### ¡Hola Mundo! | N[26] (markdown) | Conservada tal cual. |
| `O[26]` | `code` — # Soy un comentario / print("¡Hola" + texto) | N[27] (code) | Conservada tal cual. |
| `O[27]` | `code` — texto = "hola" ... texto = 333 ... | N[28] (code) | Conservada (formato PEP 8 con espacios alrededor de `*`). |
| `O[28]` | `markdown` — ### Sintaxis | N[29] (markdown) | Conservada con mención al estándar PEP 8. |
| `O[29]` | `code` — x = 1 / if x == 1: | N[30] (code) | Conservada tal cual. |
| `O[30]` | `markdown` — ### Variables | N[31] (markdown) | Conservada tal cual. |
| `O[31]` | `markdown` — ### Tipos de datos / #### Tipos Numéricos | N[32] (markdown) | Conservada tal cual. |
| `O[32]` | `code` — mi_int = 1 / mi_float = 7.0 / mi_complex = 3.14j | N[33] (code) | Conservada e integrado ejemplo útil `divmod(11, 2)` rescatado del workspace. |
| `O[33]` | `markdown` — #### Tipos secuenciales / - Listas | N[34] (markdown) | Conservada tal cual. |
| `O[34]` | `code` — alumnos = ["ranulfo", "jessy","edgar"] | N[35] (code) | Conservada la celda y variable `alumnos`; nombres personales neutralizados. |
| `O[35]` | `code` — print(alumnos) | N[36] (code) | Conservada tal cual. |
| `O[36]` | `code` — alumnos[0:2] | N[37] (code) | Conservada tal cual. |
| `— (Tip + ejemplo)` | `markdown/code` — > **Tip (Slicing):** | N[38] (markdown) | Tip pedagógico sobre slicing agregado junto a `alumnos[0:2]`. |
| `— (Ejemplo adicional)` | `markdown/code` — Slicing con range y string.ascii_letters | N[39] (code) | Ejemplo adicional de slicing rescatado del workspace, integrado sin alterar el orden original. |
| `O[37]` | `code` — (celda vacía) | Omitida | Omitida por estar completamente vacía en el original. |
| `O[38]` | `code` — mi_lista = [] / mi_lista.append(...) | N[40] (code) | Conservada tal cual. |
| `O[39]` | `code` — comentariosNorte = [...] | N[41] (code) | Neutralizada `comentariosNorte` a `comentarios_ciudad` con textos cívicos neutros, conservando el orden de celda. |
| `O[40]` | `code` — print(comentariosNorte) | N[42] (code) | Conservada; actualizada referencia a `comentarios_ciudad`. |
| `O[41]` | `code` — mi_lista[0] = 99999 | N[43] (code) | Conservada tal cual. |
| `O[42]` | `code` — comentariosNorte[3].lower().replace("compartir","") | N[44] (code) | Conservada sobre el índice `[3]` de `comentarios_ciudad` (mantiene `.lower().replace(...)`). |
| `O[43]` | `markdown` — - Tuplas: A diferencia de las listas... | N[45] (markdown) | Conservada tal cual. |
| `O[44]` | `code` — mi_tupla = (1, "Monty", True); | N[46] (code) | Conservada (eliminado punto y coma final para cumplir PEP 8 / ruff E703). |
| `O[45]` | `code` — mi_tupla[0] = 2 | N[47] (code) | Conservada como celda individual; envuelta en `try/except TypeError` para evitar fallo al ejecutar el notebook. |
| `— (Tip + ejemplo)` | `markdown/code` — > **Tip (Inmutabilidad y hash):** | N[48] (markdown) | Tip pedagógico sobre referencias mutables y `hash()` en tuplas. |
| `— (Ejemplo adicional)` | `markdown/code` — Tupla con lista interna y hash(coordenada) | N[49] (code) | Ejemplo adicional de mutabilidad de referencias y `hash()` rescatado del workspace. |
| `O[46]` | `markdown` — - Rangos: Los rangos representan una secuencia de números | N[50] (markdown) | Conservada tal cual. |
| `O[47]` | `code` — [0,1,2,3,4,5,6,7,8,9,10] / [0,5,10] | N[51] (code) | Conservada con `print()` explícito en ambas listas para mostrar ambos ejemplos. |
| `O[48]` | `code` — range(-5, 30, 5) | N[52] (code) | Conservada tal cual. |
| `O[49]` | `code` — list(range(0, 11, 2)) | N[53] (code) | Conservada tal cual. |
| `O[50]` | `code` — list(range(10)) | N[54] (code) | Conservada tal cual. |
| `O[51]` | `code` — (celda vacía) | Omitida | Omitida por estar completamente vacía en el original. |
| `O[52]` | `markdown` — #### Tipo String | N[55] (markdown) | Conservada tal cual. |
| `O[53]` | `code` — (celda vacía) | Omitida | Omitida por estar completamente vacía en el original. |
| `O[54]` | `code` — comillas_simples / comillas_dobles / comillas_triples | N[56] (code) | Conservada; reemplazado texto de relleno por ejemplo legible de cadena multilínea. |
| `O[56]` | `code` — print(comillas_simples) / print(comillas_dobles) | N[57] (code) | Conservada (ubicada inmediatamente después de O[54] bajo `#### Tipo String` para mantener coherencia temática con O[55]). |
| `O[57]` | `code` — comillas_dobles = 'permite usar "comillas" simples' | N[58] (code) | Corregida la contradicción de comillas: se usan comillas dobles externas para permitir comillas simples internas, manteniendo el orden de O[56..58]. |
| `O[58]` | `code` — print(comillas_dobles) | N[59] (code) | Conservada tal cual. |
| `— (Tip + ejemplo)` | `markdown/code` — > **Tip (Raw strings):** | N[60] (markdown) | Tip pedagógico sobre raw strings agregado al final de `#### Tipo String`. |
| `— (Ejemplo adicional)` | `markdown/code` — Raw string vs string normal con \n | N[61] (code) | Ejemplo adicional de raw strings rescatado del workspace. |
| `O[55]` | `markdown` — #### Tipo Mapping | N[62] (markdown) | Conservada (colocada inmediatamente antes de las celdas de contraste lista vs. diccionario O[59..64]). |
| `O[59]` | `code` — lista = ["hola","como","estas"] | N[63] (code) | Conservada tal cual. |
| `O[60]` | `code` — lista[0] | N[64] (code) | Conservada tal cual. |
| `O[61]` | `code` — lista[1] | N[65] (code) | Conservada tal cual. |
| `O[62]` | `code` — mi_diccionario = {"Nombre": "Carl W.", ...} | N[66] (code) | Conservada la celda; datos personales neutralizados. |
| `O[63]` | `code` — diccionario_édgar = {"Nombre": "Edgar", ...} | N[67] (code) | Conservada la celda; nombre personal y nombre de variable neutralizados. |
| `O[64]` | `code` — diccionario_édgar["Apellido"] | N[68] (code) | Conservada; actualizada referencia a `diccionario_persona`. |
| `— (Ejemplo adicional)` | `markdown/code` — Métodos útiles de diccionarios (.get, del, .items) | N[69] (code) | Ejemplo complementario sobre `.get()`, `del` e iteración con `.items()` conservado de la modernización. |
| `O[65]` | `markdown` — #### Tipo Booleano | N[70] (markdown) | Conservada tal cual. |
| `O[66]` | `code` — mi_boolean = True / mi_boolean = False | N[71] (code) | Conservada (se imprime `mi_boolean` para mostrar el resultado en pantalla). |
| `O[67]` | `code` — booleano = 8 == 9 | N[72] (code) | Conservada (usando variables `ocho` y `nueve` para evitar ruff PLR0133). |
| `O[68]` | `code` — print(booleano) | N[73] (code) | Conservada tal cual. |
| `O[69]` | `code` — type(booleano) | N[74] (code) | Conservada tal cual. |
| `O[70]` | `markdown` — ### Operadores / #### Operaciones aritméticas | N[75] (markdown) | Conservada tal cual. |
| `O[71]` | `code` — numero = 3 + 4 - 2 * 5 / 2 ** 9 % 1 / math.sqrt(numero) | N[76] (code) | Conservada (`import math` movido al inicio de la celda para cumplir ruff E402). |
| `O[72]` | `markdown` — #### Operaciones con strings | N[77] (markdown) | Conservada tal cual. |
| `O[73]` | `code` — texto = comillas_simples + ... / * 2 | N[78] (code) | Conservada e integrado ejemplo de `f-string` moderno. |
| `O[74]` | `markdown` — #### Operaciones con listas | N[79] (markdown) | Conservada tal cual. |
| `O[75]` | `code` — bajos + altos | N[80] (code) | Conservada tal cual. |
| `O[76]` | `markdown` — #### Operaciones booleanas | N[81] (markdown) | Conservada tal cual. |
| `O[77]` | `code` — variable_or / variable_and / variable_not | N[82] (code) | Conservada con `print()` y variables `verdadero`/`falso` para cumplir ruff SIM222/SIM223. |
| `O[78]` | `markdown` — #### Comparadores | N[83] (markdown) | Conservada tal cual. |
| `O[79]` | `code` — 5 < 6 | N[84] (code) | Conservada (usando variables `cinco`, `seis` para evitar ruff PLR0133). |
| `O[80]` | `code` — 5 <= 6 | N[85] (code) | Conservada usando `cinco`, `seis` (ruff PLR0133). |
| `O[81]` | `code` — 6 > 5 | N[86] (code) | Conservada usando `cinco`, `seis` (ruff PLR0133). |
| `O[82]` | `code` — 6 >= 5 | N[87] (code) | Conservada usando `cinco`, `seis` (ruff PLR0133). |
| `O[83]` | `code` — 6 == 6 | N[88] (code) | Conservada usando `seis` (ruff PLR0133). |
| `O[84]` | `code` — 6 != 5 | N[89] (code) | Conservada usando `cinco`, `seis` (ruff PLR0133). |
| `O[85]` | `code` — x = [1, 2, 3] / print(x == y) / print(x is y) | N[90] (code) | Conservada tal cual. |
| `O[86]` | `code` — x is not None | N[91] (code) | Conservada tal cual. |
| `O[87]` | `markdown` — #### El operador "in" | N[92] (markdown) | Conservada tal cual. |
| `O[88]` | `markdown` — El operador "in" se utiliza para comprobar... | N[93] (markdown) | Conservada tal cual. |
| `O[89]` | `code` — "Carl" in ["Carl", "Edo", "Rick"] | N[94] (code) | Conservada la celda; nombres personales neutralizados. |
| `O[90]` | `code` — lista = ["hola","como","estas"] | N[95] (code) | Conservada tal cual. |
| `O[91]` | `code` — "hol" in lista | N[96] (code) | Conservada tal cual. |
| `O[92]` | `code` — "hol" in "hola como estás?" | N[97] (code) | Conservada usando variable `frase` para evitar ruff PLR0133. |
| `O[93]` | `markdown` — ### Control de flujo | N[98] (markdown) | Conservada tal cual. |
| `O[94]` | `markdown` — #### If | N[99] (markdown) | Conservada tal cual. |
| `O[95]` | `code` — x = 5 / if x < 0: ... | N[100] (code) | Conservada tal cual. |
| `O[96]` | `code` — a = 9 / if a < 8: | N[101] (code) | Conservada tal cual. |
| `O[97]` | `markdown` — #### For | N[102] (markdown) | Conservada tal cual. |
| `O[98]` | `code` — print(comentariosNorte) | N[103] (code) | Conservada; actualizada referencia a `comentarios_ciudad`. |
| `O[99]` | `code` — for comentario in comentariosNorte: if "trump"... | N[104] (code) | Conservada estructura de bucle `for` + `if`; neutralizado filtro a `'parque'` sobre `comentarios_ciudad`. |
| `O[100]` | `markdown` — #### While | N[105] (markdown) | Conservada e integrado el Tip de seguridad sobre ciclos infinitos. |
| `O[101]` | `code` — contador = 0 / while True: | N[106] (code) | Corregida: se acotó el bucle infinito `while True:` con la condición `contador < 5`. |
| `O[102]` | `code` — (celda vacía) | Omitida | Omitida por estar completamente vacía al final del original. |
| `— (Nueva)` | `markdown/code` — ## Glosario | N[107] (markdown) | Sección pedagógica agregada al cierre del notebook. |
| `— (Nueva)` | `markdown/code` — ## Qué cambió respecto a la versión original | N[108] (markdown) | Sección pedagógica final documentando todos los cambios realizados. |

---

### Tabla de trazabilidad C4 — `sesion1/intro/1. Sesión-3.ipynb`

- Total de celdas originales: **130** (`O[0]..O[129]`)
- Total de celdas en versión C4: **135** (`N[0]..N[134]`)
- Celdas pedagógicas nuevas insertadas sin romper el orden original:
  - `N[1]`: `## Objetivos de la sesión`
  - `N[2]`: `## Conceptos básicos y complementarios`
  - `N[102]`: Tip con alternativa idiomática en `def` para `factorizador`
  - `N[133]`: `## Glosario`
  - `N[134]`: `## Qué cambió respecto a la versión original`

| Celda original | Tipo / Título o inicio | Equivalente nuevo | Notas (conservada / corregida / convertida / omitida y por qué) |
| --- | --- | --- | --- |
| `O[0]` | (md) `# Tercer sesión` | `N[0]` | Conservada (portada original `# Tercer sesión`); justo después se insertan `N[1]` (*Objetivos*) y `N[2]` (*Conceptos básicos y complementarios*). |
| `O[1]` | (md) `## Agenda` | `N[3]` | Conservada (`## Agenda` original intacta). |
| `O[2]` | (md) `## 1. Excepciones` | `N[4]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[3]` | (md) `### Sobre el manejo de errores *[contexto]*` | `N[5]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[4]` | (md) `Todo programa que sea propiamente escrito debe de te...` | `N[6]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[5]` | (md) `### Estrategias para el manejo de errores *[contexto]*` | `N[7]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[6]` | (md) `Desde una perspectiva simple existen dos *"escuelas"...` | `N[8]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[7]` | (md) `#### LBYL (look before you leap) *[contexto]*` | `N[9]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[8]` | (md) `La estrategia look before you leap se basa en preven...` | `N[10]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[9]` | (md) `Un caso común es el de verifica argumentos del progr...` | `N[11]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[10]` | (md) `En los dos casos primero validamos que los argumento...` | `N[12]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[11]` | (md) `#### EAFP (easier to ask for forgiveness than permis...` | `N[13]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[12]` | (md) `La estrategia de EAFP se basa en aportar la mayor ca...` | `N[14]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[13]` | (md) `### try/exept` | `N[15]` | Corregida (typo `try/exept` -> `### try/except`). |
| `O[14]` | (md) `La construcción básica para el manejo de excepciones...` | `N[16]` | Conservada + Tip PEP 8 E722 integrado al final de la celda. |
| `O[15]` | (code) `ricardo = "Ricardo"` | `N[17]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[16]` | (code) `try:` | `N[18]` | Corregida (`except:` desnudo reemplazado por `except NameError:`). |
| `O[17]` | (code) `try:` | `N[19]` | Corregida (`.format(err)` actualizado a f-string `UP032`). |
| `O[18]` | (md) `### raise` | `N[20]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[19]` | (md) `Hasta el momento hemos visto como capturar excepcion...` | `N[21]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[20]` | (code) `try:` | `N[22]` | Corregida (envuelta en `try/except ValueError` para no abortar la ejecución continua; f-string `UP032`). |
| `O[21]` | (md) `En Python 3 existe una forma alternativa de programa...` | `N[23]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[22]` | (code) `try:` | `N[24]` | Corregida (envuelta en `try/except ValueError` preservando `raise ... from err` y `exc.__cause__`; f-string `UP032`). |
| `O[23]` | (md) `### try/except...` | `N[25]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[24]` | (md) `El bloque 'try/except' puede tener cualquier cantida...` | `N[26]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[25]` | (code) `class XError(TypeError):` | `N[27]` | Corregida (normalizada indentación a 4 espacios PEP 8; mantiene demostración de orden padre-antes-que-hijo). |
| `O[26]` | (md) `Imprime *"Se capturo TypeError"*, dado que se evalúa...` | `N[28]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[27]` | (code) `class XError(TypeError):` | `N[29]` | Corregida (normalizada indentación a 4 espacios PEP 8). |
| `O[28]` | (code) `class XError(TypeError):` | `N[30]` | Corregida (normalizada indentación a 4 espacios PEP 8). |
| `O[29]` | (md) `Imprime *"Se capturo XError"*` | `N[31]` | Corregida (aclaración precisa del resultado de `O[28]` vs `O[27]` para evitar confusión al alumno). |
| `O[30]` | (md) `### try/except.../else` | `N[32]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[31]` | (md) `La siguiente forma casi completa del bloque 'try/exc...` | `N[33]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[32]` | (code) `try:` | `N[34]` | Corregida (indentación a 4 espacios y eliminado `as e` sin usar `F841`). |
| `O[33]` | (code) `try:` | `N[35]` | Corregida (eliminado `as e` sin usar `F841`). |
| `O[34]` | (md) `### try/except.../else/finally` | `N[36]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[35]` | (md) `Ahora si vamos a conocer el bloque en toda plenitud ...` | `N[37]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[36]` | (code) `try:` | `N[38]` | Corregida (`_resultado = 1 / 0`; `except Exception:` -> `except ArithmeticError:` para cumplir `BLE001`). |
| `O[37]` | (code) `def return_what():` | `N[39]` | Corregida (anotación `# noqa: B012, SIM107` para conservar la demostración didáctica de `return` dentro de `finally`). |
| `O[38]` | (code) `return_what()` | `N[40]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[39]` | (code) `def return_what():` | `N[41]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[40]` | (code) `return_what()` | `N[42]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[41]` | (md) `## 2. Comprehensions` | `N[43]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[42]` | (md) `### List comprehensions` | `N[44]` | Conservada + Tip de reproducibilidad (`random.seed(42)`). |
| `O[43]` | (code) `del_uno_al_diez = [i for i in range(1, 11)] # <- mag...` | `N[45]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[44]` | (code) `import random` | `N[46]` | Corregida (fijado `random.seed(42)` para reproducibilidad). |
| `O[45]` | (code) `[<ACCION> for <VARIABLE_OPCIONAL> in <ITERADOR>]` | `N[47]` | Convertida a Markdown (`[<ACCION> ...]` era pseudocódigo que causaba `SyntaxError`). |
| `O[46]` | (md) `### Set comprehensions` | `N[48]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[47]` | (code) `del_uno_al_diez_en_set = {i for i in range(1, 11)} #...` | `N[49]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[48]` | (md) `### Dict comprehensions` | `N[50]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[49]` | (code) `_names = [` | `N[51]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[50]` | (code) `list(zip([1, 2, 3], [4, 5, 6])) # ((1, 4), (2, 5), (...` | `N[52]` | Corregida (eliminado el espacio inicial que causaba `IndentationError`). |
| `O[51]` | (md) `### Generator expression` | `N[53]` | Corregida (eliminado espacio inicial en encabezado Markdown). |
| `O[52]` | (code) `del_uno_al_diez_gen = (i for i in range(1, 11)) ` | `N[54]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[53]` | (md) `wut wut?!` | `N[55]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[54]` | (code) `next(del_uno_al_diez_gen)` | `N[56]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[55]` | (code) `next(del_uno_al_diez_gen)` | `N[57]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[56]` | (code) `for num, i in enumerate(del_uno_al_diez_gen, 10):` | `N[58]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[57]` | (code) `next(del_uno_al_diez_gen) # ???` | `N[59]` | Corregida (envuelto `next(del_uno_al_diez_gen)` en `try/except StopIteration`). |
| `O[58]` | (md) `### Aplica para todas` | `N[60]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[59]` | (md) `**Filtro**` | `N[61]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[60]` | (code) `[i for i in range(1, 21) if i % 2]  # nones` | `N[62]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[61]` | (code) `[i for i in range(1, 21) if not i % 2]  # pares` | `N[63]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[62]` | (md) `**Anidado de expresiones**` | `N[64]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[63]` | (code) `[i * x for x in range(1, 3)` | `N[65]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[64]` | (code) `[ '{} => {}'.format(z, i * x) # [1 * 5, 3 * 5, 5 * 5...` | `N[66]` | Corregida (`.format(...)` actualizado a f-string `UP032` e indentación PEP 8). |
| `O[65]` | (md) `Lo anterior de una forma tradicional, sería:` | `N[67]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[66]` | (code) `resultado = []` | `N[68]` | Corregida (`.format(...)` actualizado a f-string `UP032`). |
| `O[67]` | (md) `**Extra, usando el *operador terniario* **` | `N[69]` | Corregida (espacio sobrante antes de `**` en Markdown). |
| `O[68]` | (code) `[i if i.endswith('x') else i + 'y'` | `N[70]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[69]` | (md) `Dicho todo lo anterior...` | `N[71]` | Conservada + Tip de legibilidad sobre evitar comprehensions excesivamente anidados. |
| `O[70]` | (md) `## 3. Generadores y corrutinas` | `N[72]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[71]` | (code) `import random` | `N[73]` | Corregida (fijado `random.seed(42)`, `ValueError` en `own_range`, f-string `UP032` en `conversation`). |
| `O[72]` | (code) `own_range` | `N[74]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[73]` | (code) `range_ = own_range(1, 10)` | `N[75]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[74]` | (code) `next(range_)` | `N[76]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[75]` | (code) `next(range_)` | `N[77]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[76]` | (code) `for i in range_:` | `N[78]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[77]` | (code) `this_is_wrong = own_range(10, 1)` | `N[79]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[78]` | (code) `next(this_is_wrong)` | `N[80]` | Corregida (envuelto `next(this_is_wrong)` en `try/except ValueError`). |
| `O[79]` | (code) `conv = conversation('Joel')` | `N[81]` | Corregida (reemplazado nombre personal por `'Ana'` para evitar PII). |
| `O[80]` | (code) `conv.send(None) # se inicializa con None o se llama ...` | `N[82]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[81]` | (code) `conv.send("Ayer llovio!")` | `N[83]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[82]` | (code) `conv.send('Que interesante no?')` | `N[84]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[83]` | (code) `conv.send("Pues no mucho...")` | `N[85]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[84]` | (code) `conv.send('WTF?')` | `N[86]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[85]` | (code) `conv.send("bye") # tambien funcionaria conv.close()` | `N[87]` | Corregida (envuelto `conv.send('bye')` en `try/except StopIteration`). |
| `O[86]` | (md) `Python 3 adicionalmente soporta 'yield from' para it...` | `N[88]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[87]` | (md) `## 4. Lambdas` | `N[89]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[88]` | (md) `Las *lambdas* es otro de los recursos usados en la p...` | `N[90]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[89]` | (code) `lambda a, b: a + b` | `N[91]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[90]` | (code) `(lambda a, b: a + b)(10, 20)` | `N[92]` | Corregida (anotación `# noqa: PLC3002` para conservar ejemplo didáctico de lambda invocada en línea). |
| `O[91]` | (code) `variable_comun = lambda a, b: a + b` | `N[93]` | Conservada (ejemplo didáctico de asignación de `lambda`; pasa `ruff check` sin `noqa` sobrante). |
| `O[92]` | (code) `variable_comun(10, 20)` | `N[94]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[93]` | (code) `variable_comun` | `N[95]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[94]` | (md) `**¡¡No tiene nombre!! ^^^^**` | `N[96]` | Conservada + Tip PEP 8 E731 integrado debajo. |
| `O[95]` | (code) `# no hagan esto en código que les importe` | `N[97]` | Conservada (antipatrón didáctico `factorizador = lambda ...` con formato limpio; pasa `ruff check`). |
| `O[96]` | (code) `factorizador` | `N[98]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[97]` | (code) `@factorizador` | `N[99]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[98]` | (code) `printer(1, 2, 3, 4, 5) # todos son enteros` | `N[100]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[99]` | (code) `printer(1, 2, 3, 4, 'Joel') # una cadena!!` | `N[101]` | Corregida (reemplazado nombre personal por `'Ana'` para evitar PII; justo después se inserta `N[102]` con alternativa recomendada en `def`). |
| `O[100]` | (md) `## 5. Módulos` | `N[103]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[101]` | (md) `Los módulos son una abstracción del lenguaje que sir...` | `N[104]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[102]` | (md) `### Importando con 'import'` | `N[105]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[103]` | (code) `import collections` | `N[106]` | Corregida (`from enum import *` -> `from enum import Enum`; se imprimen los símbolos importados para evitar `F401`). |
| `O[104]` | (md) `La sentencía 'import' no tiene una restricción sobre...` | `N[107]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[105]` | (code) `def get_pi():` | `N[108]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[106]` | (code) `get_pi()` | `N[109]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[107]` | (md) `## 6. Paquetes` | `N[110]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[108]` | (md) `El termino paquetes se refiere a la distribución de ...` | `N[111]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[109]` | (code) `import sys` | `N[112]` | Corregida (muestra `len(sys.path), sys.path[:2]` manteniendo la exploración de `sys.path`). |
| `O[110]` | (code) `import math` | `N[113]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[111]` | (code) `!ls -l` | `N[114]` | Corregida (reemplazado `!ls -l` por `localizar_intro()`, `mostrar_arbol()` y listado con `pathlib.Path`, validando `Path.cwd()` antes de agregar `BASE_INTRO` a `sys.path`). |
| `O[112]` | (code) `!tree mipaquete` | `N[115]` | Corregida (reemplazado `!tree mipaquete` por `mostrar_arbol(BASE_INTRO / 'mipaquete')`). |
| `O[113]` | (code) `#import mipaquete` | `N[116]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[114]` | (code) `!tree nssample` | `N[117]` | Corregida (reemplazado `!tree nssample` por `mostrar_arbol(BASE_INTRO / 'nssample')`). |
| `O[115]` | (code) `sys.path.append('nssample/part1')` | `N[118]` | Corregida (resuelve `part1` con `BASE_INTRO` / `Path.cwd()` verificando `.is_dir()` antes de añadir a `sys.path`). |
| `O[116]` | (code) `import frutas` | `N[119]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[117]` | (code) `frutas` | `N[120]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[118]` | (code) `import frutas.manzanas` | `N[121]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[119]` | (code) `import frutas.naranjas # esto va a fallar...` | `N[122]` | Corregida (envuelto `import frutas.naranjas` en `try/except ModuleNotFoundError`). |
| `O[120]` | (code) `sys.path.append('nssample/part2')` | `N[123]` | Corregida (resuelve `part2` con `BASE_INTRO` verificando `.is_dir()` antes de `sys.path.append`). |
| `O[121]` | (code) `print(frutas.naranjas.get())` | `N[124]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[122]` | (code) `# lo mismo para las uvas` | `N[125]` | Corregida (resuelve `part3` con `BASE_INTRO` verificando `.is_dir()` antes de `sys.path.append`). |
| `O[123]` | (code) `uvas` | `N[126]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[124]` | (code) `uvas.get()` | `N[127]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[125]` | (md) `<font color="red">¡NOTA IMPORTANTE!</font>` | `N[128]` | Conservada + Tip sobre evitar `from module import *`. |
| `O[126]` | (md) `## 7. Distribuyendo el código` | `N[129]` | Conservada (mismo contenido, tipo y posición relativa que el original). |
| `O[127]` | (md) `Distutils (parte de la librería estándar): https://d...` | `N[130]` | Actualizada a Python 3.12 (reemplazada referencia obsoleta a `distutils` eliminado en PEP 632 por `pyproject.toml`, `packaging.python.org`, `setuptools`, `pip` y `cookiecutter`). |
| `O[128]` | (md) `### Ejemplo de  'setup.py'` | `N[131]` | Actualizada (`### Ejemplo de pyproject.toml (reemplazo moderno de setup.py)`). |
| `O[129]` | (md) `'''python` | `N[132]` | Actualizada a Python 3.12 (sustituido `setup.py` con `distutils` por `pyproject.toml` con `setuptools` + `pip install -e .` + `python -m build`). |

---

### Tabla de trazabilidad C4: `sesion3/NLTK/NLP.ipynb`

- **Original (`a52d8ec`):** 136 celdas (`O[0]..O[135]`, de ellas 25 vacías).
- **Versión restaurada C4:** 91 celdas (`N[0]..N[90]`), recuperando la división granular, títulos HTML, secciones (*Introduction*, *Motivation*, *Why Python?*, *Tokenization*, *POS Tagging*, *Word Senses*, *Chunks*, *NER*, *Exercise A*, *Exercise B*, *Exercise C*, *Django!* y cierre) e integrando las 5 secciones pedagógicas (*Objetivos de la sesión* en `N[1]`, *Conceptos básicos y complementarios* en `N[2]`, *Tips* en `N[21, 31, 42, 50, 74, 84]`, *Glosario* en `N[89]` y *Qué cambió respecto a la versión original* en `N[90]`).

| Celda original | Tipo / Título o inicio | Equivalente nuevo | Notas (conservada / corregida / convertida / omitida y por qué) |
| :--- | :--- | :--- | :--- |
| `O[0]` | markdown: `<img style="display:block; float:left" src="http://static.tumblr.com/6d1...` | — (omitida) | Omitida: `<img>` con URL HTTP externa de 2013 caída (`tumblr_static_melbdjango.png`). |
| `O[1]` | markdown: `<h1 style="text-align:center; color:green"> Natural Language Processing ...` | `N[0]` | Conservada y normalizada: portada HTML original de Luciano M. Guasco (`@luchux`), corrigiendo etiqueta `<h2>`/`<h3>` sin cerrar y añadiendo nota de adaptación a Python 3.12 (`ds-312`). (Después se insertan `N[1]` *Objetivos de la sesión* y `N[2]` *Conceptos básicos y complementarios*.) |
| `O[2]` | markdown: `<img style="display:inline-block; float:center" src="http://adamhoddinot...` | — (omitida) | Omitida: `<img>` con URL HTTP externa de 2013 caída (`common-code-logo.png`). |
| `O[3]` | markdown: `<br>` | — (omitida) | Omitida: celda separadora de diapositiva con `<br>` sin contenido. |
| `O[4]` | markdown: `<br>` | — (omitida) | Omitida: celda separadora de diapositiva con `<br>` sin contenido. |
| `O[5]` | markdown: `<br> <br> <br> <br> <br>` | — (omitida) | Omitida: celda separadora de diapositiva con `<br>` sin contenido. |
| `O[6]` | markdown: `<br> <br> <br> <br> <br> <br>` | — (omitida) | Omitida: celda separadora de diapositiva con `<br>` sin contenido. |
| `O[7]` | markdown: `<h2> Why me? I am not A. Turing!!!! </h2>` | `N[3]` | Conservada: encabezado HTML `<h2>Why me? I am not A. Turing!!!!</h2>`. |
| `O[8]` | code: `from IPython.display import Image Image(filename='imgs/viclone.png', emb...` | — (omitida) | Omitida: `from IPython.display import Image; Image(filename='imgs/viclone.png', embed=True)`; el archivo local `imgs/viclone.png` no existe en el repositorio y se evita importar `IPython.display`. |
| `O[9]` | markdown: `<br> <br> <br> <br> <br> <br> <br>` | — (omitida) | Omitida: celda separadora de diapositiva con `<br>` sin contenido. |
| `O[10]` | markdown: `<h2 style="text-align:center"> Topics during this presentation: <h2>` | `N[4]` | Conservada: título HTML `<h2 style="text-align:center">Topics during this presentation:</h2>` (etiqueta de cierre corregida). |
| `O[11]` | markdown: `<img style="position:absolute;bottom:-10px;right:-20px; height:100px;wid...` | — (omitida) | O[11] Omitida: `<img>` con URL HTTP externa de 2013 caída (`bender.gif`). |
| `O[12]` | markdown: `<section style="font-size:18px"> <ul> <li>Definition</li> <li>Motivation...` | `N[5]` | Conservada: lista HTML `<section>` con los temas de la presentación. |
| `O[13]` | markdown: `<p style="text-align:centre; font-color:blue; font-size:30px">THERE IS A...` | `N[6]` | Conservada: cita de Isaac Asimov (corregidos atributos CSS `text-align:center; color:blue` y etiqueta `</p>`). |
| `O[14]` | markdown: `<h1>Introduction</h1> <hr>` | `N[7]` | Conservada: encabezado `<h1>Introduction</h1><hr>`. |
| `O[15]` | markdown: `<h2><li>NLP: Field of Computer Science and Linguistics: interaction betw...` | `N[8]` | Conservada: definición de NLP como campo de Ciencia de la Computación y Lingüística. |
| `O[16]` | markdown: `<h2><li>It is a wide field, where the main objective is to enrich comput...` | `N[9]` | Conservada: objetivo principal de enriquecer algoritmos con procesamiento de lenguaje natural. |
| `O[17]` | markdown: `<h2><li>By “natural language”: the daily use of human language, evolving...` | `N[10]` | Conservada: definición de lenguaje natural en uso cotidiano y dinámico. |
| `O[18]` | markdown: `<h2><li>The complexity:  Ambiguity inherited in human language. Differen...` | `N[11]` | Conservada: complejidad y ambigüedad del lenguaje humano. |
| `O[19]` | markdown: `<h1>Motivation</h1> <hr>` | `N[12]` | Conservada: encabezado `<h1>Motivation</h1><hr>`. |
| `O[20]` | markdown: `<h2><li>Old data and information is being transformed in digital media. ...` | `N[13]` | Conservada: transformación de información histórica y nueva en formato digital. |
| `O[21]` | markdown: `<h2><li>We need the capacity to automatically recognize content in this ...` | `N[14]` | Conservada: necesidad de reconocimiento automático y cómputo a gran escala. |
| `O[22]` | markdown: `- Automatic Summarization - Bots! Pew bot, Hubbot! image me drunk. - Tra...` | `N[15]` | Conservada: lista en Markdown de aplicaciones de NLP (resumen, bots, traducción, NER, POS, parsing, etc.). |
| `O[23]` | markdown: `<h1> Why Python? </h1> <hr> <h2 style="float:right"> Really!?</2>` | `N[16]` | Conservada: encabezado `<h1>Why Python?</h1><hr>` con subtítulo `Really!?` (reemplazado `float:right` por `text-align:right` para evitar desbordamiento visual). |
| `O[24]` | markdown: `<h2>"Everything Should Be Made as Simple as Possible, But Not Simpler" A...` | `N[17]` | Conservada: cita atribuida a A. Einstein sobre simplicidad. |
| `O[25]` | markdown: `<h4> for example inserting an local image in IPython html... </h4>` | `N[18]` | Conservada con nota editorial: subtítulo original sobre insertar imágenes locales en IPython, aclarando que `imgs/c1.png` y `imgs/c2.png` no existen en el repositorio. |
| `O[26]` | code: `from IPython.display import Image Image(filename='imgs/c1.png', embed=Tr...` | — (omitida) | Omitida: `Image(filename='imgs/c1.png', embed=True)`; archivo local inexistente en el repositorio. |
| `O[27]` | code: `from IPython.display import Image Image(filename='imgs/c2.png', embed=Tr...` | — (omitida) | Omitida: `Image(filename='imgs/c2.png', embed=True)`; archivo local inexistente en el repositorio. |
| `O[28]` | markdown: `<h2><li>"Why A? because not B" is a good, but not the best argument. Pyt...` | `N[19]` | Conservada: argumento sobre Python práctico y flexible. |
| `O[29]` | markdown: `<h2><li> Natural Language Toolkit in Python. SciKit Learning algorithms ...` | `N[20]` | Conservada: mención a NLTK y algoritmos de Scikit-learn en Python. |
| `O[30]` | markdown: `<br> <br>` | — (omitida) | Omitida: celda separadora de diapositiva con `<br><br>` sin contenido. |
| `O[31]` | markdown: `<h1>Basic Operations of NLP </h1> <h1>Tokenization</h1> <hr>      <h2><l...` | `N[21]` | Conservada + Tip: encabezados `Basic Operations of NLP / Tokenization` (corregido typo `vant` -> `want`) y agregado Tip sobre recursos NLTK predescargados en `ds-312`. |
| `O[32]` | code: `import nltk #dirty, but we will use it laterz from nltk import sent_toke...` | `N[22]` | Conservada: `import nltk` y `from nltk import sent_tokenize, word_tokenize`, con ejemplo comentado de `nltk.download(...)` para entornos nuevos. |
| `O[33]` | code: `sentences = sent_tokenize("The world is huge. All human populations poss...` | `N[23]` | Conservada: ejemplo de `sent_tokenize(...)` y salida `sentences` (formateado limpio conforme a `ruff`). |
| `O[34]` | code: `tokens = word_tokenize(sentences[2])` | `N[24]` | Conservada: `tokens = word_tokenize(sentences[2])`. |
| `O[35]` | code: `tokens` | `N[25]` | Conservada: expresión `tokens`. |
| `O[36]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[37]` | markdown: `<h1>POS Tagging</h1> <hr> <h2><li>The process of tagging each word, into...` | `N[26]` | Conservada: encabezado `<h1>POS Tagging</h1><hr>` y viñetas explicativas. |
| `O[38]` | markdown: `<img src="http://files.doobybrain.com/wp-content/uploads/2009/05/im-so-a...` | — (omitida) | Omitida: `<img>` con URL HTTP externa de 2013 caída (`im-so-adjective-i-verb-nouns.jpg`). |
| `O[39]` | code: `from nltk import pos_tag  #this is a Classifier, given a token assign a ...` | `N[27]` | Conservada: `from nltk import pos_tag` con los comentarios originales del profesor. |
| `O[40]` | code: `tags = pos_tag(tokens)` | `N[28]` | Conservada: `tags = pos_tag(tokens)`. |
| `O[41]` | code: `tags` | `N[29]` | Conservada: expresión `tags`. |
| `O[42]` | markdown: *(vacía)* | — (omitida) | Omitida: celda Markdown vacía en el original. |
| `O[43]` | markdown: `<img src="https://encrypted-tbn3.gstatic.com/images?q=tbn:ANd9GcSFZ2l8g_...` | — (omitida) | Omitida: `<img>` con URL externa de 2013 (`encrypted-tbn3.gstatic.com`, enlace antiguo/externo). |
| `O[44]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[45]` | markdown: `<h1>Word Senses</h1> <h3><li>In linguistics, a word sense is one of the ...` | `N[30]` | Conservada: encabezado `<h1>Word Senses</h1>` y explicación de polisemia (*bench*) y WordNet. |
| `O[46]` | code: `from IPython.display import Image Image(filename='imgs/ws1.png', embed=T...` | — (omitida) | Omitida: `Image(filename='imgs/ws1.png', embed=True)`; archivo local inexistente en el repositorio. |
| `O[47]` | code: `from IPython.display import Image Image(filename='imgs/ws2.png', embed=T...` | — (omitida) | Omitida: `Image(filename='imgs/ws2.png', embed=True)`; archivo local inexistente en el repositorio. |
| `O[48]` | markdown: `<h3> Lets see some functions to handle meanings in tokens </h3> <h4> wor...` | `N[31]` | Conservada + Tip: introducción a funciones de `synsets` en WordNet más Tip aclarando que `.definition()` es un método en NLTK 3.x. |
| `O[49]` | code: `from nltk.corpus import wordnet as wn #loading wordnet module  wn.synset...` | `N[32]` | Conservada: `from nltk.corpus import wordnet as wn` y `wn.synsets("human")`. |
| `O[50]` | code: `wn.synsets('human')[0].definition` | `N[33]` | Corregida (Python 3 / NLTK 3): `wn.synsets("human")[0].definition()` en lugar del atributo `.definition`. |
| `O[51]` | code: `wn.synsets('human')[1].definition` | `N[34]` | Corregida (Python 3 / NLTK 3): `wn.synsets("human")[1].definition()` en lugar del atributo `.definition`. |
| `O[52]` | code: `human = wn.synsets('Human',pos=wn.NOUN)[0] human` | `N[35]` | Conservada: `human = wn.synsets("Human", pos=wn.NOUN)[0]`. |
| `O[53]` | code: `human.hypernyms()` | `N[36]` | Conservada: `human.hypernyms()`. |
| `O[54]` | code: `human.hyponyms()` | `N[37]` | Conservada: `human.hyponyms()`. |
| `O[55]` | code: `bike = wn.synsets('bicycle')[0] bike` | `N[38]` | Conservada: `bike = wn.synsets("bicycle")[0]`. |
| `O[56]` | code: `girl = wn.synsets('girl')[1] girl` | `N[39]` | Conservada: `girl = wn.synsets("girl")[1]`. |
| `O[57]` | code: `bike.wup_similarity(human)` | `N[40]` | Conservada: `bike.wup_similarity(human)`. |
| `O[58]` | code: `girl.wup_similarity(human)` | `N[41]` | Conservada: `girl.wup_similarity(human)`. |
| `O[59]` | markdown: `<h1>Chunks</h1> <hr>  <h2><li>Chunking is the process of collecting patt...` | `N[42]` | Conservada + Tip: encabezado `<h1>Chunks</h1><hr>` con viñetas originales y Tip sobre usar `print(...)` en lugar de `svgling`. |
| `O[60]` | markdown: `<img width=580px height=150px src="http://nltk.googlecode.com/svn/trunk/...` | `N[43]` | Convertida: reemplazada la imagen caída `nltk.googlecode.com/.../chunk-segmentation.png` por un bloque de texto equivalente mostrando la segmentación `NP`. |
| `O[61]` | code: `from nltk import word_tokenize,pos_tag from nltk.chunk import RegexpPars...` | `N[44]` | Corregida (`ruff`): `from nltk.chunk import RegexpParser` y definición de `chunker` (se omitió el re-import redundante de `word_tokenize, pos_tag` ya importados en `N[22]`/`N[27]` para cumplir F811). |
| `O[62]` | code: `print tags print chunker.parse(tags)` | `N[45]` | Corregida (Python 3): `print(tags)` y `print(chunker.parse(tags))` con paréntesis de función. |
| `O[63]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[64]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[65]` | markdown: `<h1>Entity Recognition - Chunking</h1> <hr> <h2><li>Part of chunking. We...` | `N[46]` | Conservada: encabezado `<h1>Entity Recognition - Chunking</h1><hr>` y descripción de `ne_chunk`. |
| `O[66]` | code: `from nltk.chunk import ne_chunk` | `N[47]` | Conservada: `from nltk.chunk import ne_chunk`. |
| `O[67]` | code: `sentence = "Daryl A. is the head of the coworking place Commoncode Corp....` | `N[48]` | Conservada: oración de ejemplo (`Daryl A. ... Commoncode Corp. ... Melbourne, Australia.`) y `pos_tags`. |
| `O[68]` | code: `ne_chunk(pos_tags)` | `N[49]` | Corregida: `print(ne_chunk(pos_tags))` para renderizar el árbol en texto plano sin depender de `svgling`. |
| `O[69]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[70]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[71]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[72]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[73]` | markdown: `<h1> Excercise A: Frequency Distribution of Words, Lenguage Models </h1>...` | `N[50]` | Conservada + Nota/Tip: encabezado `<h1>Exercise A: Frequency Distribution of Words, Language Models</h1>`, nota sobre reemplazo sintético `data/transcript_sintetico.json` y Tip sobre `freq_dist[w_low] += 1` (en lugar de `.inc()`). |
| `O[74]` | code: `from camplight import Request, Campfire from settings import CAMPFIRE_BO...` | — (omitida) | Omitida: `from camplight import Request, Campfire` y `from settings import CAMPFIRE_BOT` (dependencia privada de Campfire fuera de `environment.yml` y credenciales privadas). |
| `O[75]` | code: `campfire_request = Request('https://commoncode.campfirenow.com', CAMPFIR...` | — (omitida) | Omitida: conexión privada `Request('https://commoncode.campfirenow.com', CAMPFIRE_BOT)` con `camplight`. |
| `O[76]` | code: `room = campfire.room('Common Code') room.join()` | — (omitida) | Omitida: `campfire.room('Common Code'); room.join()` con `camplight`. |
| `O[77]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[78]` | code: `alldays = [] for i in range(1,30):     day = room.transcript("2013/07/" ...` | — (omitida) | Omitida: bucle `room.transcript('2013/07/' + str(i))` dependiente de la API privada de Campfire. |
| `O[79]` | code: `import pickle` | `N[51]` | Convertida: reemplaza `import pickle` por `import json` y `from pathlib import Path` para cargar el dataset sintético en JSON. |
| `O[80]` | code: `#fwrite = open('transcript.july','w+') #pickle.dump(alldays, fwrite) #fw...` | — (omitida) | Omitida: celda comentada `#fwrite = open('transcript.july','w+') / pickle.dump(...)` obsoleta tras sustituir `transcript.july` por `data/transcript_sintetico.json`. |
| `O[81]` | code: `fopen = open('transcript.july','r') alldays = pickle.load(fopen)` | `N[52]` | Convertida: reemplaza `pickle.load(open('transcript.july'))` por lectura con `Path` de `data/transcript_sintetico.json` (semilla 42), asignando `alldays = transcript_raw["mensajes"]`. |
| `O[82]` | code: `len(alldays)` | `N[53]` | Conservada: `len(alldays)` (devuelve `60`). |
| `O[83]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[84]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[85]` | code: `import pandas as pd` | `N[54]` | Conservada: `import pandas as pd`. |
| `O[86]` | code: `df = pd.DataFrame(alldays)  df = df[df.body.notnull()]  df = df[df.user_...` | `N[55]` | Corregida: `df = pd.DataFrame(alldays)` filtrando `df["texto"].notna()` (adaptado al esquema de `transcript_sintetico.json`, sin el `user_id` hardcodeado del chat privado). |
| `O[87]` | code: `df` | `N[56]` | Conservada/adaptada: `df.head()` para inspección limpia de las primeras filas. |
| `O[88]` | code: `from nltk.corpus import stopwords` | `N[57]` | Conservada: `from nltk.corpus import stopwords`. |
| `O[89]` | code: `stops = stopwords.words('english') stops.extend('.,[,],,,(,),;,\',?,",:,...` | `N[58]` | Corregida: `stops = set(stopwords.words("english"))` y `stops.update([...])` para búsqueda eficiente y sintaxis limpia. |
| `O[90]` | code: `freq_dist = nltk.FreqDist() for message in df.body:     for word in word...` | `N[59]` | Corregida (NLTK 3): reemplaza `freq_dist.inc(word)` por `freq_dist[w_low] += 1` normalizando a minúsculas y filtrando tokens alfanuméricos. |
| `O[91]` | code: `import matplotlib fig = matplotlib.pyplot.gcf() fig.set_size_inches(18.5...` | `N[60]` | Corregida (NLTK 3 / Matplotlib): usa `import matplotlib.pyplot as plt`, `plt.figure(...)`, `freq_dist.plot(10, ..., show=False)` y `plt.show()` (elimina argumento posicional `50` inválido en NLTK 3). |
| `O[92]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[93]` | markdown: `<h3> Language Model </h3> <h2> A statical language model, its a set of p...` | `N[61]` | Conservada: explicación `<h3>Language Model</h3>` sobre modelos estadísticos de probabilidad de palabras. |
| `O[94]` | code: `words = [] for message in df.body:     for word in word_tokenize(message...` | `N[62]` | Corregida (`ruff` PERF402): construye `words` con comprensión de listas sobre `df["texto"]`. |
| `O[95]` | code: `text_model = nltk.Text(words)` | `N[63]` | Conservada: `text_model = nltk.Text(words)`. |
| `O[96]` | code: `text_model.generate(100)` | `N[64]` | Corregida: `text_model.generate(40, random_seed=42)` con semilla fija para reproducibilidad. |
| `O[97]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[98]` | markdown: `<h1> Can We use NLTK data for create a Language Model? Sure! </h1>` | `N[65]` | Conservada: encabezado `<h1>Can we use NLTK data to create a Language Model? Sure!</h1>`. |
| `O[99]` | code: `moby = nltk.Text(nltk.corpus.gutenberg.words('melville-moby_dick.txt'))` | `N[66]` | Conservada: `moby = nltk.Text(nltk.corpus.gutenberg.words("melville-moby_dick.txt"))`. |
| `O[100]` | code: `moby.generate(60)` | `N[67]` | Corregida: `moby.generate(60, random_seed=42)` con semilla fija para reproducibilidad. |
| `O[101]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[102]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[103]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[104]` | markdown: `<h1>Excercise B: </h1>` | `N[68]` | Conservada: encabezado `<h1>Exercise B:</h1>`. |
| `O[105]` | markdown: `<h2>Sentiment Analyisis</h2>  <hr>` | `N[69]` | Conservada: subtítulo `<h2>Sentiment Analysis</h2><hr>`. |
| `O[106]` | markdown: `<h3> Is a phrase expresing a positive opinion? a negative opinion? how c...` | `N[70]` | Conservada: pregunta guía y estrategia de descomposición en tokens para medir opinión positiva/negativa. |
| `O[107]` | markdown: `<h2>Before proceeding I need to explain something. Classification</h2>` | `N[71]` | Conservada: subtítulo `<h2>Before proceeding I need to explain something. Classification</h2>`. |
| `O[108]` | markdown: `<h3>In machine learning and statistics, classification is the problem of...` | `N[72]` | Conservada: definición de clasificación en aprendizaje automático y estadística. |
| `O[109]` | markdown: `<h3> Looking the diagram. </h3> <h3><li> categories: Circle, Square</li>...` | `N[73]` | Conservada con nota: descripción del diagrama 2D (`Circle`, `Square`, `IQ`, `Test Score`), anotando que la imagen externa `ml4.png` ya no está disponible. |
| `O[110]` | markdown: `<img height=500px width=600px src="http://georgemdallas.files.wordpress....` | — (omitida) | Omitida: `<img>` con URL HTTP externa de 2013 caída (`georgemdallas.files.wordpress.com/.../ml4.png`). |
| `O[111]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[112]` | markdown: `<h2> Lets Classify Text! </h2>` | `N[74]` | Conservada + Tip: encabezado `<h2>Let's Classify Text!</h2>` más Tip sobre división entera `//` en Python 3. |
| `O[113]` | code: `#We will use movie reviews, already separated as positive and negative. ...` | `N[75]` | Conservada: comentario introductorio y `from nltk.corpus import movie_reviews`. |
| `O[114]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[115]` | code: `import nltk.classify.util from nltk.classify import NaiveBayesClassifier...` | `N[76]` | Corregida (Python 3): división entera `//` en `neg_len_train` y `pos_len_train`, diccionario por comprensión en `word_feats`, `print(...)` formateado, y eliminación de re-import redundante de `movie_reviews` (`ruff` F811). |
| `O[116]` | code: `classifier.` | — (omitida) | Omitida: celda con sintaxis rota intencional `classifier.` sin solución. |
| `O[117]` | code: `#SO WE TRAINED A CLASSIFIER FOR MOVIE REVIEWS. IT MEANS, FOR EVERY WORD ...` | `N[77]` | Conservada: celda de comentarios explicando el modelo Naive Bayes entrenado (`P(W|NEG)` y `P(W|POS)`). |
| `O[118]` | code: `sentence = "Colin is so miserable, it makes me amazing" tokens = [word f...` | `N[78]` | Corregida: evaluación de oración 1 filtrando `stops` en minúsculas (`w.lower()`) y convirtiendo `pos_tag(tokens)` a lista. |
| `O[119]` | code: `feats = word_feats( [word for (word,_) in pos_tags] ) feats` | `N[79]` | Conservada: `feats = word_feats([word for (word, _) in pos_tags])`. |
| `O[120]` | code: `classifier.classify(feats)` | `N[80]` | Conservada: `classifier.classify(feats)` (predice `'pos'`). |
| `O[121]` | code: `sentence = "Luchux is a miserable presenter, a destructor of devices and...` | `N[81]` | Corregida: evaluación de oración 2 filtrando adjetivos (`pos[1] == "JJ"`) con `w.lower() not in stops`. |
| `O[122]` | code: `feats = word_feats( [word for (word,_) in pos_tags] ) feats` | `N[82]` | Conservada: `feats = word_feats([word for (word, _) in pos_tags])`. |
| `O[123]` | code: `classifier.classify(feats)` | `N[83]` | Conservada: `classifier.classify(feats)` (predice `'neg'`). |
| `O[124]` | markdown: `<h1> Another Excercise: Classifying News Documents in Categories: sport,...` | `N[84]` | Conservada + Tip: encabezado `<h1>Another Exercise: Classifying News Documents...</h1>` más Tip sobre `most_common(1500)`, `random.seed(42)` y partición sin fuga de datos (`[:350]` / `[350:]`). |
| `O[125]` | code: `from nltk.corpus import brown from random import shuffle from  nltk impo...` | `N[85]` | Corregida (Python 3 + metodología): `most_common(1500)` en lugar de `keys()[:1500]`, `random.seed(42)` antes de `random.shuffle(documents)`, `test_set = doc_features_set[350:]` (corrige traslape de 200 documentos con `[:350]`), sin importar `apply_features` sin usar (`ruff` F401), usando `brown_classifier` e imprimiendo predicción `'adventure'` para `'cn02'` y exactitud `0.5133`. |
| `O[126]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[127]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[128]` | markdown: `<h1> Django! </h1> <h2><li>The problem here arise when we want to keep t...` | `N[86]` | Conservada: diapositiva `<h1>Django!</h1>` con la discusión original del profesor sobre servir modelos NLP en producción (`pickle`, `Memcache`, `Celery`, `RabbitMQ`). |
| `O[129]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[130]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |
| `O[131]` | markdown: `<h1> Thats all Folks! </h1>  <h1> Questions?, Comments?, Opinions? </h1>` | `N[87]` | Conservada: cierre `<h1>That's all Folks!</h1>` y preguntas. |
| `O[132]` | markdown: `<h3> Keep working, research, dig, code, play with Natural Language Proce...` | `N[88]` | Conservada: mensaje final de motivación `Keep working, research, dig, code, play with Natural Language Processing...`. |
| `O[133]` | markdown: *(vacía)* | — (omitida) | Omitida: celda Markdown vacía en el original. |
| `O[134]` | markdown: `<img height=300px widht=300px src="http://sexualityinart.files.wordpress...` | — (omitida) | Omitida: `<img>` con URL HTTP externa de 2013 caída (`alan-turing-2.jpg`). |
| `O[135]` | code: *(vacía)* | — (omitida) | Omitida: celda de código vacía en el original. |

#### Celdas pedagógicas nuevas agregadas (sin celda homóloga 1:1 en el original)

| Celda nueva | Tipo / Sección | Ubicación / Propósito |
| :--- | :--- | :--- |
| `N[1]` | markdown / `## Objetivos de la sesión` | Justo después de la portada (`N[0]`); sintetiza metas de NLP, modelos de lenguaje y clasificación. |
| `N[2]` | markdown / `## Conceptos básicos y complementarios` | Justo después de los objetivos; define Tokenización, POS, WordNet/Synsets, Chunking/NER y Naive Bayes. |
| `N[89]` | markdown / `## Glosario` | Al final del notebook; glosario técnico de referencia rápida. |
| `N[90]` | markdown / `## Qué cambió respecto a la versión original` | Al final del notebook; resume modernización a `ds-312`, omisiones y cambios numéricos verificados. |

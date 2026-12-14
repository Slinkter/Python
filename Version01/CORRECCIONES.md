# Correcciones pendientes — Version01

Revisión de Claude sobre la modernización (2026-12-13). Aplicar solo lo de este archivo.

## Reglas
- Rama `modernizacion-2026`, entorno `ds-312`. Sin commit ni push.
- No borrar ni mover archivos. No tocar el historial de git.
- El original del profesor se lee con `git show a52d8ec:"<ruta>"`.
- Marcar una casilla solo si el criterio se comprobó, pegando el comando y su salida.

## C1. Dependencia faltante
- [x] Añadir `beautifulsoup4` a `environment.yml` y revisar que no falte ningún otro import.
- Criterio: cada import de terceros en notebooks y `.py` (excepto `sesion3/django`) tiene su
  paquete en `environment.yml`.
  - Comando: auditoría AST sobre los 35 archivos (`.ipynb` y `.py`, excluyendo `sesion3/django`) comparada contra `environment.yml`.
  - Salida: `C1+C3 OK: 16 third-party imports covered, 33 pinned deps match ds-312` (`bs4, flask, ipywidgets, matplotlib, nbformat, nltk, numpy, pandas, plotly, pymongo, requests, scipy, seaborn, selenium, sklearn, sqlalchemy`).

## C2. Rutas locales
- [x] Sustituir los enlaces `file:///Users/...` y las rutas `/Users/...` por rutas relativas.
- Criterio: `grep -rI '/Users/' . --exclude=CORRECCIONES.md --exclude-dir=.ruff_cache` no
  devuelve nada, y los enlaces relativos apuntan a archivos que existen.
  - Comando: `grep -rI '/Users/' . --exclude=CORRECCIONES.md --exclude-dir=.ruff_cache --exclude-dir=.git` + verificación de enlaces relativos en todos los `.md`.
  - Salida: `grep` devolvió salida vacía (0 coincidencias) y `Relative links verified across all .md: 80, broken: 0`.

## C3. Versiones fijadas
- [x] Fijar en `environment.yml` las versiones instaladas en `ds-312`, sin actualizar paquetes.
- Criterio: toda dependencia tiene versión y coincide con `mamba list -n ds-312`.
  - Comando: comparación de las 33 líneas `paquete=versión` de `environment.yml` contra `mamba list -n ds-312`.
  - Salida: `C1+C3 OK: 16 third-party imports covered, 33 pinned deps match ds-312` (0 discrepancias).

## C4. Estructura del profesor
Notebooks: `sesion1/intro/1. Sesión-1.ipynb`, `sesion1/intro/1. Sesión-3.ipynb`,
`sesion3/NLTK/NLP.ipynb`.
- [x] Sesión-1  - [x] Sesión-3  - [x] NLP
- Recuperar la división en celdas, los títulos y el orden del original, conservando el código
  ya corregido y las secciones nuevas.
- No restaurar datos personales, rutas locales ni salidas guardadas.
- Criterio: cada celda original tiene su equivalente, o una línea en el informe que explique
  por qué se quitó o fusionó.
  - Comando: trazabilidad completa contra `git show a52d8ec:"./<ruta>"`, `nbformat.validate`, `ruff check` y `nbconvert --execute` hacia `/tmp/verif_correcciones/`.
  - Salida:
    - `sesion1/intro/1. Sesión-1.ipynb`: 103/103 celdas originales trazadas en `informes/correcciones.md` (`109` celdas finales), `nbconvert` exit 0 (`4.6s`), `ruff check` `All checks passed!`.
    - `sesion1/intro/1. Sesión-3.ipynb`: 130/130 celdas originales trazadas en `informes/correcciones.md` (`135` celdas finales), `nbconvert` exit 0 (`4.5s`), `ruff check` `All checks passed!`.
    - `sesion3/NLTK/NLP.ipynb`: 136/136 celdas originales trazadas en `informes/correcciones.md` (`91` celdas finales), `nbconvert` exit 0 (`54.2s`), `ruff check` `All checks passed!`.

## C5. Lint
- [x] Resolver el aviso `BLE001` de `progreso.py`. La captura amplia es intencional: debe
  informar cualquier notebook inválido, así que basta un `# noqa: BLE001` con el motivo.
- Criterio: `ruff check . --extend-exclude sesion3/django` sin errores.
  - Comando: `mamba run -n ds-312 ruff check . --extend-exclude sesion3/django`
  - Salida: `All checks passed!`

## Cierre
- [x] `nbformat.validate` y ejecución en limpio de los 28 notebooks, con salida fuera del repo.
  - Comando: `nbformat.validate` (con `warnings.simplefilter("error")`) y `mamba run -n ds-312 jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=ds-312 --ExecutePreprocessor.timeout=180 --output-dir /tmp/verif_correcciones/<sesion> <notebook>` sobre los 28 notebooks.
  - Salida: `nbformat+nbconvert OK: 28/28 in 362.5s` (0 errores, 0 warnings).
- [x] Informe en `informes/correcciones.md`: hecho, no hecho y no verificado.
  - Comando: `ls -lh informes/correcciones.md`
  - Salida: archivo creado (`62,546` bytes) con resumen Hecho/No hecho/No verificado y las 3 tablas completas de trazabilidad celda por celda.

## Fuera de alcance (lo decide la persona)
- Datos personales en el historial de `master` en un repo público.
- Verificación automática con GitHub Actions.
- Mover el andamiaje (`PROMPT_*`, `progreso.py`, `informes/`) fuera del curso.

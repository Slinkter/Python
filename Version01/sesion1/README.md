# Sesión 1 — Introducción a Python y Primera Práctica con Pandas

Fundamentos del lenguaje Python 3.12, estructuras de control, funciones, clases, módulos/paquetes y análisis exploratorio inicial sobre datos de encuesta.

## Notebooks y módulos

1. [`intro/1. Sesión-1.ipynb`](intro/1.%20Sesi%C3%B3n-1.ipynb): entorno `mamba`/`conda`, JupyterLab, tipos básicos, listas, tuplas, diccionarios y control de flujo.
2. [`intro/1. Sesión-2.ipynb`](intro/1.%20Sesi%C3%B3n-2.ipynb): funciones, `*args`/`**kwargs`, closures, decoradores, `Decimal`, `OrderedDict` y programación orientada a objetos (`MiClase`).
3. [`intro/1. Sesión-3.ipynb`](intro/1.%20Sesi%C3%B3n-3.ipynb): excepciones, generadores, `Enum`, empaquetado moderno (`pyproject.toml` + `setuptools`), paquetes locales (`mipaquete/`, `nssample/`).
4. [`1. Sesión-4 Práctica Encuesta.ipynb`](1.%20Sesi%C3%B3n-4%20Pr%C3%A1ctica%20Encuesta.ipynb): carga y visualización agregada con `pandas` y `matplotlib` sobre `Encuesta.xlsx`.

## Datasets y privacidad

- [`Encuesta.xlsx`](Encuesta.xlsx) (hoja `Form Responses 1`, 43 × 8): **anonimizada** eliminando la columna `Timestamp` y añadiendo `id_respuesta` (`1..43`). El notebook muestra únicamente resúmenes y gráficas agregadas sin imprimir respuestas individuales crudas.

## Ejecución en `ds-312`

```bash
mamba run -n ds-312 jupyter lab
```

# Sesión 0 — Dataset de Mortalidad Materna (Referencia)

Esta carpeta contiene el dataset histórico de referencia del curso, preparado en UTF-8 para prácticas exploratorias de datos públicos en salud.

## Contenido

- [`mortalidad_materna_2002-2014.csv`](mortalidad_materna_2002-2014.csv): 15,330 filas × 58 columnas, codificado en **UTF-8** (origen original en `latin-1`, SINAIS / Secretaría de Salud de México, 2002–2014).

## Notas de modernización

- Se eliminaron copias redundantes (`mortalidad_materna_02-14.zip` y `mortalidad_materna_2002-2014.xlsx`) tras verificar duplicación en Fase 1.
- Se recodificó el CSV a UTF-8 para abrir directamente con `pd.read_csv(Path("mortalidad_materna_2002-2014.csv"), low_memory=False)` en el entorno `ds-312`.
- No contiene notebooks propios; queda disponible como dataset de apoyo del curso.

# Prompt: modernizar Version01 (sesiones 0–6)

## 1. Contexto

Repositorio `Datajupyer/Version01`: curso antiguo de ciencia de datos ("Resolviendo Problemas
Públicos por medio de Datos"), sesiones `sesion1`–`sesion6` más los datos de `sesion0`.
Tiene 35 notebooks (sin contar checkpoints), escritos entre Python 2.7 y 3.14.
Actúa como data engineer / MSc en Data Science e IA que hereda el curso y le da mantenimiento.
Fuera de alcance: `Version02`, `Version03`, `Practiva`.

## 2. Problemas detectados (punto de partida, confirmar antes de corregir)

| Problema | Dónde |
|---|---|
| Kernel Python 2.7 (7 notebooks) | sesion4 (Probabilidad), sesion5 (3), sesion6 (Classification, Clustering, svm) |
| `sklearn.cross_validation`, eliminado | sesion3 Chapter 2; sesion6 Naive Bayes y ML-CSCE-685 |
| `.ix`, eliminado de pandas | sesion4 Práctica; sesion5 y sesion6 Classification |
| `raw_input`; `open(..., 'rU')` (falla desde Python 3.11) | sesion5 Regression; sesion5/6 Classification y Clustering |
| Librerías abandonadas: `dryscrape`, `tflearn` | sesion3; sesion6 Neural Networks |
| URL de Heroku (plan gratuito cerrado en 2022), probablemente caída | sesion3/Untitled.ipynb |
| Requiere un servidor MongoDB local | sesion3/DatabaseConnectors |
| Falta `transcript.july` | sesion3/NLTK/NLP.ipynb |
| Posible archivo faltante `pedidos.csv` (ver si el notebook lo genera) | sesion2 Fuentes de datos |
| Archivos idénticos duplicados: 2 notebooks y 2 CSV | sesion5 = sesion6 |
| ZIP de 105 MB que parece duplicar la carpeta descomprimida | sesion2 |
| Notebooks `Untitled` y `workspace` sin nombre ni narrativa | varias sesiones |
| `train.csv` (Titanic, 891 filas) presente en dos sitios | sesion2 y sesion4 |

## 3. Tareas (fases con checklist)

### Quién hace qué
- **Orquestador (planifica con Gemini 4 Neon)**: planifica, lanza sus propios subagentes, consolida y es el
  único que escribe `DIAGNOSTICO.md`, `README.md` y `CHANGELOG.md`.
- **Subagentes de Gemini, en paralelo**: uno por sesión. Cada uno diagnostica, corrige y
  verifica **solo su carpeta**, y escribe su informe en `informes/sesionN.md`.
- Si no puedes lanzar subagentes en paralelo, dilo antes de empezar; no lo simules.

| Subagente | Carpetas |
|---|---|
| A | `sesion0` + `sesion1` |
| B | `sesion2` |
| C | `sesion3` (incluye flask, django, scrapy) |
| D | `sesion4` |
| E | `sesion5` |
| F | `sesion6` |

Formato obligatorio de cada hallazgo:
`archivo | celda N | evidencia literal | categoría (CORREGIR, ACTUALIZAR, REESCRIBIR, ELIMINAR, DATOS) | propuesta | confianza`
Un hallazgo sin evidencia literal se descarta.

### Entorno
Usar el entorno mamba `ds-312` (`mamba run -n ds-312 <comando>`). No crear otro entorno.
Si faltan paquetes (hoy faltan, entre otros, `ruff`, `nltk`, `xlrd` y `tables`), listarlos
y pedir aprobación antes de instalarlos con `mamba install -n ds-312`.

### Barra de progreso (obligatoria)
Al terminar cada paso, ejecutar:
`mamba run -n ds-312 python progreso.py marcar <sesionN> <diagnostico|reescrito|verificado>`
La preparación y el cierre se marcan con `marcar general preparacion` y `marcar general cierre`.
Marcar solo lo realmente terminado. Además, escribir en el chat una línea por cada avance.

### Fase 0 — Preparación
- [ ] Confirmar la rama `modernizacion-2026`. No tocar los cambios ajenos (`version04`, `Practiva`).
- [ ] Crear `environment.yml` a partir de `ds-312`.
- [ ] Marcar `general preparacion`.

### Fase 1 — Diagnóstico (A–F en paralelo, sin modificar notebooks)
- [ ] A  - [ ] B  - [ ] C  - [ ] D  - [ ] E  - [ ] F
- [ ] Orquestador: consolidar en `DIAGNOSTICO.md`.
- [ ] **PARAR**: presentar el diagnóstico, los borrados/movimientos y los paquetes por
      instalar, y esperar aprobación.

### Fase 2 — Datos y rutas (orquestador, antes de paralelizar)
- [ ] Inventariar cada dataset: existe, abre, filas/columnas, quién lo usa.
- [ ] Reparar rutas con `pathlib`, relativas al notebook.
- [ ] Dato faltante: (a) descargar de una fuente oficial verificada, con URL, licencia y checksum;
      (b) si no existe, generarlo con semilla fija y marcarlo como **sintético**;
      (c) si no es posible, documentarlo como pendiente.
- [ ] Unificar duplicados (afectan a E y F) y mover con `git mv`, actualizando referencias.

### Fase 3 — Reescritura (A–F en paralelo)
Cada subagente repite este **agentic loop** por notebook:
1. **Plan**: qué celdas cambian y por qué.
2. **Contexto**: leer el notebook completo y consultar la documentación actual.
3. **Acción**: editar.
4. **Verificación**: ejecutar en limpio. Si falla, corregir (máximo 3 intentos; luego reportar).
- [ ] A  - [ ] B  - [ ] C  - [ ] D  - [ ] E  - [ ] F

### Fase 4 — Cierre
- [ ] Ejecutar todos los notebooks con el kernel de `ds-312`.
- [ ] README por sesión y README general.
- [ ] `CHANGELOG.md`: qué se corrigió, eliminó, sustituyó y qué queda pendiente.
- [ ] Marcar `general cierre`.

## 4. Restricciones

- No inventar: ni datos, ni URLs, ni APIs, ni resultados. Lo no verificado se marca `PENDIENTE`.
- Respetar la estructura y el orden pedagógico del profesor original. Conservar la autoría.
- No borrar ni mover nada sin aprobación. No hacer commit ni push sin que se pida.
- No reescribir lo que ya funciona y sigue vigente.
- Una librería abandonada se sustituye por una vigente, explicando el cambio en el notebook.
- No ejecutar scraping contra sitios que lo prohíban; usar HTML local de ejemplo si es necesario.
- Revisar `Encuesta.xlsx`, `PAGOS_ENERO_2017.xlsx` y el formato de contratos por datos
  personales antes de compartirlos con cualquier servicio externo.

Referencias para contrastar conceptos:
- Documentación oficial: https://docs.python.org/3/
- W. McKinney, *Python for Data Analysis*, 3.ª ed.: https://wesmckinney.com/book/
- J. VanderPlas, *Python Data Science Handbook*: https://jakevdp.github.io/PythonDataScienceHandbook/
- Guía de usuario de scikit-learn: https://scikit-learn.org/stable/user_guide.html

## 5. Resultado esperado

Repositorio mantenible y ejecutable con estándares de 2026: Python 3.12, entorno `ds-312`
descrito en `environment.yml`, `ruff`, `pathlib`, f-strings, semillas fijas, `Pipeline` de scikit-learn.

Cada notebook conserva su contenido y añade:
1. Objetivos de la sesión (al inicio).
2. Tips junto a las celdas donde ayudan.
3. Conceptos básicos y complementarios, breves.
4. Glosario (al final).
5. Sección "Qué cambió respecto a la versión original".

## 6. Verificación (definición de "hecho")

- [ ] `nbformat.validate` pasa en todos.
- [ ] `jupyter nbconvert --to notebook --execute` termina sin errores, escribiendo la salida
      fuera del repo. Las celdas que necesitan red o servicios externos se listan aparte.
- [ ] `ruff check` sin errores.
- [ ] Ninguna ruta absoluta ni referencia a archivos inexistentes.
- [ ] Cada cambio de resultado numérico frente al original está explicado.
- [ ] Informe final: hecho / no hecho / no verificado, por sesión.

**Empieza por las fases 0 y 1 y detente en el punto de aprobación.**

---

## Cómo lanzarlo (para la persona, no para el modelo)

Terminal 1, la barra de progreso:

```bash
cd ~/Documents/GitHub/Datajupyer/Version01
~/miniforge3/envs/ds-312/bin/python progreso.py ver
```

Terminal 2, Gemini en modo interactivo para poder aprobar permisos:

```bash
cd ~/Documents/GitHub/Datajupyer/Version01
# En /model, elegir Orchestrator: Planner Gemini 4 Neon (high), Executor Gemini 4 Hydrogen (high)
agy --model gemini-pro-orchestrator-neon --mode accept-edits \
  -i "Lee PROMPT_MODERNIZACION.md y ejecútalo."
```

Al final, Claude revisa: diff por carpeta, ejecución propia de los notebooks, URLs y APIs
nuevas, y que no haya desaparecido contenido del profesor original.

Este flujo envía el contenido del repo a Google: revisar antes los `.xlsx`.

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

### Roles
- **Orquestador (tú)**: planifica, verifica informes, edita archivos. Es el único que escribe.
- **Subagentes `haiku`** (tipo `Explore`, solo lectura): uno por sesión. Leen y reportan.

Formato obligatorio de cada hallazgo:
`archivo | celda N | evidencia literal | categoría (CORREGIR, ACTUALIZAR, REESCRIBIR, ELIMINAR, DATOS) | propuesta | confianza`
Un hallazgo sin evidencia literal se descarta. Antes de aplicar uno, abre la celda y confírmalo.

### Fase 0 — Preparación
- [ ] Crear la rama `modernizacion-2026`. No tocar los cambios ajenos ya presentes (`Version04`, `Practiva`).
- [ ] Crear `pyproject.toml` y un entorno con `uv`, Python 3.12.
- [ ] Crear el skill `.claude/skills/modernizar-notebook/SKILL.md` con el estándar del bloque 5.
- [ ] Crear un hook `PostToolUse` (matcher `Edit|Write|NotebookEdit`) en `.claude/settings.json`
      que valide con `nbformat.validate` todo `.ipynb` editado y salga con código 2 si es inválido.
- [ ] Extraer código y markdown de cada notebook a texto plano (sin outputs) en el scratchpad,
      para que los subagentes gasten menos tokens.

### Fase 1 — Diagnóstico (subagentes en paralelo)
- [ ] Subagente A: sesion0 + sesion1
- [ ] Subagente B: sesion2
- [ ] Subagente C: sesion3 (incluye flask, django, scrapy)
- [ ] Subagente D: sesion4
- [ ] Subagente E: sesion5
- [ ] Subagente F: sesion6
- [ ] Orquestador: verificar y consolidar en `DIAGNOSTICO.md`
- [ ] **PARAR**: presentar el diagnóstico y la lista de borrados/movimientos, y esperar aprobación.

### Fase 2 — Datos y rutas
- [ ] Inventariar cada dataset: existe, abre, filas/columnas, quién lo usa.
- [ ] Reparar rutas con `pathlib`, relativas al notebook.
- [ ] Dato faltante: (a) descargar de una fuente oficial verificada, con URL, licencia y checksum;
      (b) si no existe, generarlo con semilla fija y marcarlo como **sintético**;
      (c) si no es posible, documentarlo como pendiente.
- [ ] Unificar duplicados y mover archivos con `git mv`, actualizando las referencias.

### Fase 3 — Reescritura (una sesión a la vez, en orden 1→6)
Para cada sesión ejecutar el **agentic loop**:
1. **Plan**: qué celdas cambian y por qué.
2. **Contexto**: leer el notebook completo; consultar la documentación actual (Context7).
3. **Acción**: editar.
4. **Verificación**: ejecutar en limpio. Si falla, corregir (máximo 3 intentos; luego reportar).
- [ ] sesion1  - [ ] sesion2  - [ ] sesion3  - [ ] sesion4  - [ ] sesion5  - [ ] sesion6

### Fase 4 — Cierre
- [ ] Ejecutar todos los notebooks en un entorno limpio.
- [ ] README por sesión y README general.
- [ ] `CHANGELOG.md`: qué se corrigió, eliminó, sustituyó y qué queda pendiente.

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

Repositorio mantenible y ejecutable con estándares de 2026: Python 3.12, `uv` con versiones
fijadas en lockfile, `ruff`, `pathlib`, f-strings, semillas fijas, `Pipeline` de scikit-learn.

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

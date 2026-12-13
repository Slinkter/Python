# Variante: Gemini hace el trabajo pesado, Claude revisa

## Uso

Con Antigravity CLI (`agy` 1.5.30), desde `Version01`.

Diagnóstico (solo lectura):

```bash
agy --model gemini-4-neon-medium --mode plan --sandbox \
  -p "Lee PROMPT_MODERNIZACION.md y PROMPT_GEMINI.md y sigue este último. Modo DIAGNOSTICO, sesion1."
```

Corrección (después de que Claude revise el informe y tú apruebes, en la rama `modernizacion-2026`):

```bash
agy --model gemini-4-neon-medium --mode accept-edits --sandbox \
  -p "Lee PROMPT_MODERNIZACION.md y PROMPT_GEMINI.md y sigue este último. Modo CORRECCION, sesion1, solo los hallazgos aprobados en DIAGNOSTICO.md."
```

Para sesiones difíciles, sube a `gemini-4-neon-high`.

Antes de usarlo: esto envía el contenido del repo a Google. Revisa primero los `.xlsx`
por si tienen datos personales.

## Instrucciones para Gemini

Lee en `PROMPT_MODERNIZACION.md` el prompt completo (contexto, problemas, restricciones, resultado y
verificación). Cúmplelo con estas diferencias:

- No uses subagentes, skills ni hooks de Claude.
- Trabaja **una sola sesión** por ejecución.
- Modo DIAGNOSTICO: no modifiques nada. Entrega los hallazgos en el formato de la sección
  "Roles", con evidencia literal.
- Modo CORRECCION: aplica solo lo aprobado. No borres, muevas ni hagas commit.
- Termina con: archivos tocados, comandos ejecutados con su salida real, y pendientes.
  Si no ejecutaste algo, dilo.

## Revisión de Claude (tras cada sesión)

- [ ] `git diff --stat`: solo se tocó la sesión pedida.
- [ ] Validar y ejecutar los notebooks por cuenta propia, sin confiar en el informe.
- [ ] Comprobar URLs y APIs nuevas contra documentación oficial.
- [ ] Confirmar que no desapareció contenido del profesor original.
- [ ] Devolver correcciones concretas a Gemini (máximo 2 rondas; luego corrige Claude).

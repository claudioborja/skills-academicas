---
name: revisor-citas-consistencia-bibliografica
description: Úsalo cuando el usuario necesite comprobar que las citas del cuerpo coinciden con la bibliografía final, detectar referencias huérfanas, entradas faltantes, datos inconsistentes, fuentes sin DOI/acceso completo, revistas o editoriales depredadoras y mezclas de estilo bibliográfico dentro de un mismo documento.
---

# Revisor De Citas Y Consistencia Bibliográfica

## Automatización Previa

Reutilizar el informe de `$automatizador-referencias` si corresponde a la misma versión del manuscrito, la misma norma y el mismo alcance. Si falta un informe aplicable, ejecutar el cotejo de citas y bibliografía. Para IEEE, tanto el informe reutilizado como el nuevo cotejo deben corresponder a la obra completa y haberse ejecutado con `--style ieee --strict`. Normalizar las entradas solo si la revisión lo requiere.

## Objetivo

Este skill audita la relación entre citas y referencias finales. Revisa integridad, consistencia formal y correspondencia entre cuerpo del texto y bibliografía.

## Cuándo usarlo

- al final del proceso de escritura
- cuando el manuscrito pasó por varias manos
- cuando existen sospechas de mezcla de estilos
- antes de entrega o publicación

## Flujo de trabajo

1. Identifica la norma bibliográfica activa.
   - En IEEE, cargar la guía de `gestor-referencias-academicas` y comprobar el informe numérico indicado en Automatización previa. Revisar localizadores, números repetidos, orden de primera aparición y rangos heredados; no renumerar ni borrar automáticamente. No confundir formato numérico con cumplimiento IEEE integral.
2. Lista todas las citas del cuerpo.
3. Lista todas las entradas de la bibliografía.
4. Cruza ambos conjuntos y detecta faltantes o sobrantes.
5. Revisa inconsistencias de autor, año, título, DOI, revista/editorial y estilo.
6. Si el alcance incluye admisibilidad o procedencia, reutiliza el informe vigente del [filtro editorial](../filtro-editoriales-depredadoras/SKILL.md) y remite las fuentes pendientes o dudosas. Informa por separado el DOI y acceso, el dictamen editorial y los errores de citación.
7. Si existe una política editorial adicional, revisa su cumplimiento. En un encargo de formato, conserva las fuentes. En una revisión sistemática, comunica al responsable del protocolo los hallazgos que puedan afectar a la inclusión y conserva el corpus hasta su resolución.

## Validación final

- toda cita tiene referencia
- toda referencia usada aparece citada
- no hay mezcla de estilos
- no hay años o autores inconsistentes
- los hallazgos de admisibilidad y los dictámenes rojos, cuando se evaluaron, figuran por separado con su evidencia y estado
- si existe una política editorial adicional, queda claramente separada de la norma bibliográfica base

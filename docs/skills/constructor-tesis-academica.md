# Constructor de Tesis Académica

Construye, diagnostica, organiza y revisa tesis, tesinas, trabajos de grado, proyectos de titulación y disertaciones desde el tema inicial hasta la preentrega. Usarlo para planteamiento del problema, objetivos, preguntas o hipótesis, justificación, marco teórico, metodología, resultados, discusión, conclusiones, recomendaciones, matriz de consistencia, operacionalización, coherencia entre secciones, normas universitarias o respuesta a tutor y jurado.

## Ejemplo de uso

```text
Usa $constructor-tesis-academica para diagnosticar y construir una tesis con coherencia entre problema, método, resultados y cierre.
```

## Guía operativa

### Objetivo

Construye o revisa la tesis como un conjunto articulado: el problema, los objetivos, la teoría, el método, los resultados, la discusión y las conclusiones deben guardar coherencia entre sí. Usa `$editor-en-jefe` para coordinar el proceso y esta skill para las decisiones propias de una tesis.

### Regla central

Antes de redactar, identifica la etapa del trabajo y la normativa institucional aplicable. No completes secciones siguiendo una plantilla sin atender al contenido. Conserva las citas textuales, transcripciones, DOI, URL, tablas, figuras, anexos, instrumentos, código, fórmulas y datos empíricos.

### Flujo

1. Determina si el material disponible es una idea, un anteproyecto, algunas secciones, una tesis completa, una versión de preentrega o una respuesta a observaciones.
2. Alinear título, problema, objetivo general, objetivos específicos, preguntas o hipótesis, variables o categorías y alcance.
3. Construir la matriz de consistencia cuando el enfoque o la institución la requieran. Leer `references/matriz-consistencia.md`.
4. Ordenar secciones conforme a la guía universitaria; si no existe, usar la estructura común como propuesta sujeta a adaptación.
5. Revisa primero la lógica y la evidencia. Pasa luego a la redacción y la continuidad, y deja el formato y la preentrega para el cierre.
6. Antes de cerrar discusión y conclusiones, activar `$verificador-resultados-investigacion` cuando existan cálculos, tablas, figuras, categorías o afirmaciones empíricas comprobables. Resolver o declarar errores, inconsistencias, límites de verificación y revisiones metodológicas pendientes.
7. Comprueba que cada objetivo tenga respaldo teórico, método, resultado, discusión y conclusión correspondientes. Si cambia un resultado, revisa también todas las partes que dependen de él.
8. Entregar versión revisada, cambios realizados, pendientes críticos, informe de verificación cuando corresponda y siguiente acción.

### Coordinación

- Al redactar o reescribir una sección, revisa el estilo con [$humanizador](../../humanizador/SKILL.md) cuando el contenido cuente con respaldo suficiente. Respeta la guía institucional y conserva el alcance de las afirmaciones.
- Usar `$redaccion-articulo-cientifico-imryd` para convertir una contribución de la tesis en artículo.
- Usar `$verificador-resultados-investigacion` para comprobar resultados y documentar cada corrección; su automatización no sustituye revisión estadística, metodológica o disciplinar.
- No humanizar antes de resolver problema, objetivos, método, resultados y citas.

### Referencias

- Leer `references/diagnostico-tesis.md` para decidir etapa y riesgos.
- Leer `references/estructura-capitulos.md` para orientar la arquitectura.
- Leer `references/matriz-consistencia.md` para comprobar trazabilidad.

## Recursos incluidos

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/diagnostico-tesis.md`](../../constructor-tesis-academica/references/diagnostico-tesis.md) | Diagnóstico de tesis |
| [`references/estructura-capitulos.md`](../../constructor-tesis-academica/references/estructura-capitulos.md) | Estructura común de tesis |
| [`references/matriz-consistencia.md`](../../constructor-tesis-academica/references/matriz-consistencia.md) | Matriz de consistencia |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../constructor-tesis-academica/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`constructor-tesis-academica/SKILL.md`](../../constructor-tesis-academica/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.

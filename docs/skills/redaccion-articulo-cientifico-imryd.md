# Redacción Artículo Científico IMRyD

Redacta, estructura, diagnostica y revisa artículos científicos de alto nivel con lógica IMRyD o IMRAD: título, resumen, palabras clave, introducción, métodos, resultados, discusión, conclusiones, limitaciones, tablas, figuras, citas, respuesta a revisores y adecuación a las normas de la revista. Usar cuando Codex necesite convertir tesis, informes, resultados de investigación, capítulos o borradores en artículos publicables; planificar un artículo desde cero; auditar la coherencia científica; preparar manuscritos para envío; o coordinar esta tarea con editor-en-jefe, los gestores de referencias APA 7 o IEEE, el revisor de resúmenes y palabras clave, el gestor de tablas y figuras, la humanización académica y la respuesta a observaciones.

## Ejemplo de uso

```text
Usa $redaccion-articulo-cientifico-imryd para planificar, redactar o revisar un artículo científico con estructura IMRyD.
```

## Guía operativa

### Objetivo

Orientar la preparación de artículos científicos con estructura IMRyD/IMRAD y según los criterios de la revista. Coordinar las skills académicas pertinentes cuando se requiera planificación, gestión de citas y tablas, revisión del resumen o del estilo, respuesta a pares o control bibliográfico.

### Regla Central

No inventar datos, resultados, fuentes, tamaños muestrales, instrumentos, análisis estadísticos, aprobaciones éticas ni hallazgos. Cuando falte evidencia empírica, señalar qué falta y proponer cómo obtenerla o limitar el alcance de la redacción.

### Activación Operativa

Usar esta skill como skill principal cuando el producto final sea un artículo científico, aunque el material de origen sea una tesis, informe, base de datos, capítulo o borrador narrativo.

Si el usuario aún está definiendo el tema o comparando artículos similares, activar antes `$explorador-temas-articulos` para clasificar literatura, separar originales/revisiones, detectar vacíos y proponer preguntas investigables.

Si el usuario pide una ruta completa, activar primero `$editor-en-jefe` para diagnosticar etapa y luego volver a esta skill para la arquitectura de artículo.

Si el usuario entrega un artículo ya escrito, activar primero `$auditor-articulo-imryd` para detectar secciones faltantes, señales de objetivo, método, resultados, discusión, limitaciones y checklist de envío.

Si el artículo reutiliza resultados, presenta cifras contradictorias o incluye datos/código/tablas suficientes para reproducir controles, activar `$verificador-resultados-investigacion` antes de cerrar resultados, discusión y conclusiones. No tratar un control aritmético correcto como certificación metodológica.

Si el usuario pide citas, bibliografía o normas de revista:
- usar `$automatizador-referencias` para auditoría mecánica de citas, DOI y referencias antes de aplicar estilo;
- usar `$gestor-referencias-academicas` cuando la revista, área o usuario pida IEEE;
- usar `$gestor-referencias-academicas` cuando la revista, área o usuario pida APA 7;
- usar `$revisor-citas-consistencia-bibliografica` antes de entrega;
- usar `$ajustes-editoriales-bibliograficos` si la revista impone reglas propias.

### Flujo De Trabajo

1. Diagnosticar el tipo de artículo: original empírico, revisión, estudio de caso, comunicación breve, ensayo científico, artículo metodológico o artículo derivado de tesis.
2. Identificar revista, audiencia, idioma, norma bibliográfica, límite de palabras y estructura requerida. Si falta revista, trabajar con IMRyD estándar y dejar advertencia.
3. Precisar la pregunta, la brecha, el objetivo y la contribución. No redactar resultados sin datos verificables.
4. Verificar los resultados disponibles con el alcance que permitan sus fuentes. Documentar por separado errores confirmados, inconsistencias, resultados no verificables y asuntos que requieren revisión metodológica; no corregir el manuscrito sin trazabilidad.
5. Diseñar el mapa IMRyD:
   - Introducción: problema, literatura crítica, brecha, objetivo e hipótesis/pregunta.
   - Métodos: diseño, muestra/corpus, instrumentos, procedimiento, análisis, ética y reproducibilidad.
   - Resultados: hallazgos ordenados por pregunta/objetivo, tablas/figuras y datos sin interpretación excesiva.
   - Discusión: interpretación, comparación con literatura, contribución, implicaciones, limitaciones y futuras líneas.
6. Revisar resumen, título y palabras clave al final, no al inicio, salvo que el usuario pida un esquema preliminar.
7. Coordinar citas, tablas, figuras, estilo y respuesta a revisores con las skills correspondientes. Al redactar o reescribir prosa, aplicar [$humanizador](../../humanizador/SKILL.md) en la revisión de los pasajes ya respaldados por la evidencia. Conservar las convenciones IMRyD, los resultados y el alcance de las afirmaciones.
8. Concluir con la lista de control de envío y los riesgos pendientes.

### Criterios De Calidad

Comprobar que pregunta, objetivo, método, resultados y discusión estén alineados. Señalar como inconsistencia cualquier promesa de una sección que otra no satisfaga.

Separar con claridad:
- resultado observado;
- interpretación del resultado;
- comparación con estudios previos;
- implicación práctica o teórica;
- limitación real del estudio.

Evitar afirmaciones infladas como "se demuestra", "se comprueba definitivamente" o "impacto significativo" si el diseño y los datos no lo sostienen.

### Coordinación Con Otras Skills

Leer `references/conexiones-skills.md` cuando la tarea requiera citas IEEE/APA, conversión desde tesis, revisión de abstract, tablas/figuras, respuesta a pares o humanización del manuscrito.

Usar `$verificador-resultados-investigacion` para controles reproducibles y revisión trazable de resultados; remitir la validez del diseño, modelo o interpretación a revisión metodológica o disciplinar.

Leer `references/estructura-imryd.md` cuando se vaya a planificar, redactar o revisar secciones IMRyD.

Leer `references/checklist-envio.md` antes de entregar un manuscrito final, una carta al editor o una respuesta a revisores.

### Antes de redactar: guia metodologica

Identificar primero el método activo. Si el proyecto usa `$revision-sistematica-kitchenham`, conservar su protocolo, criterios y trazabilidad; esta skill organiza el informe sin generar protocolo, cribado ni conteos PRISMA. La ruta general siguiente se aplica solo cuando es compatible con el método elegido.

Si el proyecto usa PRISMA 2020, PRISMA-ScR, PRISMA-P o PRISMA-S, activar `$revision-sistematica-prisma` para seleccionar la guía/extensión, auditar protocolo, búsqueda, cribado, flujo y checklist. Esta skill conserva esas decisiones y organiza el artículo sin inventar artefactos faltantes.

Si el usuario aún define tema o tipo de artículo, usar `$explorador-temas-articulos` para exploración preliminar. Para artículos de revisión, no redactar como PRISMA/PRISMA-ScR sin protocolo, búsquedas, cribado y conteos trazables; derivar esos faltantes a `$revision-sistematica-prisma`. Para otros diseños, alinear IMRyD con la guía pertinente: STROBE, CONSORT 2025, COREQ/SRQR, STARD, TRIPOD, CARE o SPIRIT.

### Salida Esperada

Según el pedido, entregar uno de estos productos:
- diagnóstico del manuscrito y ruta de trabajo;
- esquema IMRyD comentado;
- redacción o reescritura de secciones;
- resumen/abstract y palabras clave;
- tabla de correspondencia objetivo-método-resultados-discusión;
- informe consolidado e informes individuales de resultados observados, cuando la verificación forme parte del encargo;
- checklist de envío;
- respuesta técnica a observaciones de revisores.

Al finalizar, indicar brevemente qué quedó listo, qué información falta y qué skill complementaria conviene activar si aplica.

## Recursos incluidos

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/checklist-envio.md`](../../redaccion-articulo-cientifico-imryd/references/checklist-envio.md) | Checklist De Envío A Revista |
| [`references/conexiones-skills.md`](../../redaccion-articulo-cientifico-imryd/references/conexiones-skills.md) | Conexiones Con Otras Skills |
| [`references/estructura-imryd.md`](../../redaccion-articulo-cientifico-imryd/references/estructura-imryd.md) | Estructura IMRyD/IMRAD |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../redaccion-articulo-cientifico-imryd/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`redaccion-articulo-cientifico-imryd/SKILL.md`](../../redaccion-articulo-cientifico-imryd/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.

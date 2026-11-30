# Gestor de Referencias Académicas

Busca, verifica y utiliza fuentes académicas para respaldar afirmaciones y formatear citas y bibliografía en APA 7 o IEEE. Usar para fortalecer borradores, consultar fuentes completas, organizar evidencia o cambiar de norma bibliográfica; la selección de estudios de una revisión corresponde a su protocolo.

## Ejemplo de uso

```text
Usa $gestor-referencias-academicas para respaldar este texto con fuentes verificadas y aplicar la norma APA 7 o IEEE del proyecto.
```

## Guía operativa

### Selección del modo

- **Respaldo de afirmaciones:** localizar, leer y verificar fuentes antes de incorporarlas.
- **Formato APA 7:** leer [references/apa7-practico.md](../../gestor-referencias-academicas/references/apa7-practico.md).
- **Formato IEEE:** leer [references/ieee-practico.md](../../gestor-referencias-academicas/references/ieee-practico.md).

Para presentación IEEE de un manuscrito completo, leer [la ruta de plantilla y revisión](../../maquetacion-academica-preentrega/references/ieee-presentacion.md). No aplicar maquetación ni auditoría APA a una obra IEEE. Las referencias generadas desde DOI son borradores y requieren revisión por tipo de fuente.
- **Conversión de norma:** conservar las fuentes y las afirmaciones respaldadas; rehacer citas y bibliografía de forma coordinada.

Conservar la norma del manuscrito si ya es consistente. Si no hay norma identificable y afecta al resultado, solicitar ese dato. No cargar ambas guías cuando solo se use una.

Si el encargo incluye cumplimiento APA del documento completo, leer también [la guía de maquetación APA](../../maquetacion-academica-preentrega/references/apa7-docx.md), distinguir trabajo estudiantil/profesional y coordinar la revisión de presentación. La corrección bibliográfica sola no certifica portada, estilo, estadística, tablas ni todo el manual. Resolver casos especiales con fuentes oficiales y declarar lo no verificado.

### Reglas comunes

No inventar autores, fechas, DOI, páginas, resultados ni citas. Antes de respaldar una afirmación, abrir y leer el texto completo y el pasaje pertinente: el título, el resumen o una coincidencia de palabras no bastan para demostrar que la fuente la respalda.

Seguir la política del proyecto descrita en [../editor-en-jefe/references/perfiles-editoriales.md](../../editor-en-jefe/references/perfiles-editoriales.md). El perfil histórico que prioriza fuentes con DOI es una política de selección. No forma parte de APA ni de IEEE. Si el encargo se limita a corregir el formato, no buscar, excluir o sustituir fuentes por iniciativa propia.

Con Kitchenham activo, su protocolo gobierna admisión, descarga, revisión manual y trazabilidad. Esta skill solo verifica el respaldo y da formato a fuentes admitidas; no cambia criterios de inclusión ni introduce requisitos de DOI o PRISMA.

Con `$revision-sistematica-prisma` activo, respetar su protocolo y distinguir registros, informes y estudios. Esta skill apoya búsqueda, metadatos y citación, pero no decide elegibilidad, razones de exclusión, conteos del flujo ni cumplimiento de la checklist.

### Flujo

En libros, seguir la sección de evidencia de [producción editorial integrada](../../editor-en-jefe/references/produccion-editorial-eficiente.md). Antes de repetir una búsqueda o extracción, consultar los originales, las extracciones y las decisiones del proyecto. Recuperar cada pasaje con su contexto y localizador: una coincidencia de búsqueda o la admisión de una fuente no demuestra que respalde la afirmación. No exigir aprobación individual del usuario, salvo que lo indiquen una instrucción o un protocolo. Registrar los cambios que invaliden evidencia ya utilizada.

1. Identificar la norma, la política de fuentes, el alcance de la intervención y la carpeta del proyecto.
2. Usar `$automatizador-referencias` cuando haga falta inventariar metadatos, DOI, duplicados o correspondencia entre citas y bibliografía.
3. En modo de respaldo, identificar la afirmación concreta y sus límites; buscar fuentes pertinentes según [references/busqueda-y-descarga.md](../../gestor-referencias-academicas/references/busqueda-y-descarga.md).
4. Evaluar reputación y procedencia con `$filtro-editoriales-depredadoras`; distinguir una alerta de una exclusión justificada.
5. Leer la evidencia, registrar el archivo y el localizador, y precisar qué afirmación respalda. No trasladar conclusiones de un contexto a otro sin justificación.
6. Formatear con la guía de la norma activa. En IEEE, numerar por primera aparición y reutilizar el número; en APA, mantener autor-año y datos verificables.
7. Comprobar citas frente a bibliografía con `$revisor-citas-consistencia-bibliografica` cuando el alcance lo requiera. Entregarle el informe mecánico disponible e indicar qué versión y norma se auditaron.
8. Marcar datos o respaldos pendientes. Apartar fuentes descartadas conservando trazabilidad; no borrar originales automáticamente.

### Archivos

Respetar las rutas de un protocolo o proyecto existente. En libros con estructura canónica, usar `05_investigacion_bibliografia/fuentes_activas/<norma>/` y `05_investigacion_bibliografia/metadata/<norma>/`; `<norma>` es `apa7` o `ieee`. En tareas breves, usar la carpeta elegida sin imponer una estructura de libro.

### Extractor común de PDF

Leer [../editor-en-jefe/references/portabilidad.md](../../editor-en-jefe/references/portabilidad.md) para intérpretes y dependencias.

```text
python3 editor-en-jefe/scripts/ejecutar.py gestor-referencias-academicas/scripts/pdf_a_contexto.py "ruta/fuente.pdf" --out "ruta/lectura.md" --json-out "ruta/lectura.json" --profile fuente
```

Acepta PDF, carpeta y URL directa. Para descargas, proporcionar `--download-dir` con la carpeta del proyecto. Los perfiles `fuente`, `imryd` y `tesis` solo priorizan vocabulario: no cambian el método ni verifican semánticamente la evidencia.

Las descargas HTTP(S) reciben nombre único y no reemplazan PDFs existentes; límite de 50 MiB y comprobación de firma PDF (no certifica integridad del documento). Los reportes no pueden coincidir con entradas ni entre sí; `--overwrite` permite reemplazar solo reportes. Con el lanzador, la sustitución requiere además `--permitir-sobrescritura` antes del script. Conservar la URL original registrada en el contexto; el nombre descargado no identifica por sí solo la fuente.

### Glosarios y entrega

Respaldar cada definición con una fuente pertinente y consultada; distinguir paráfrasis de cita literal y verificar localizadores. Presentar el glosario según el perfil editorial de la obra.

Entregar el texto o la bibliografía solicitados e indicar los pendientes relevantes. Comprobar la correspondencia entre citas y referencias, incluidas las excepciones de la norma (p. ej., comunicaciones personales). Mantener los datos trazables y aplicar una sola norma. La extracción mecánica no equivale a una lectura crítica, y la ausencia de alertas no certifica el conjunto.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/pdf_a_contexto.py`](../../gestor-referencias-academicas/scripts/pdf_a_contexto.py) | Convierte PDFs academicos en un paquete de lectura compacto para el skill |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/apa7-practico.md`](../../gestor-referencias-academicas/references/apa7-practico.md) | APA 7: citas y referencias |
| [`references/busqueda-y-descarga.md`](../../gestor-referencias-academicas/references/busqueda-y-descarga.md) | Búsqueda, lectura y trazabilidad |
| [`references/ieee-practico.md`](../../gestor-referencias-academicas/references/ieee-practico.md) | IEEE: citas y referencias |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_descargas.py`](../../gestor-referencias-academicas/tests/test_descargas.py) | Recurso auxiliar: Test descargas. |
| [`tests/test_extractor.py`](../../gestor-referencias-academicas/tests/test_extractor.py) | El extractor común conserva el contenido sin imponer un estilo de cita. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../gestor-referencias-academicas/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`gestor-referencias-academicas/SKILL.md`](../../gestor-referencias-academicas/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.

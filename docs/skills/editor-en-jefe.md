# Editor en jefe

Coordina las skills académicas y editoriales según el producto y la etapa del manuscrito. Usar para organizar proyectos de libro, tesis, artículo o revisión y seleccionar apoyos sin duplicar intervenciones.

## Ejemplo de uso

```text
Usa $editor-en-jefe para diagnosticar este proyecto y decidir qué skills activar en cada etapa.
```

## Guía operativa

### Responsabilidad

Coordina el uso de esta colección. Identifica el producto, la etapa, el encargo, el método, la norma y los materiales disponibles. Activa solo las especialidades que hagan falta. Una corrección breve no requiere completar todo el flujo ni crear un proyecto de libro.

Consultar [references/mapa-responsabilidades.md](../../editor-en-jefe/references/mapa-responsabilidades.md) para elegir la skill y sus límites. Cada script especializado pertenece a su skill; el lanzador general está en `scripts/ejecutar.py`.

### Reglas compartidas

El lanzador revisa posibles colisiones entre entradas y salidas, así como la existencia previa de archivos indicados con `--out`, `--json-out`, `--report`, `--csv-out` y `--backup`. Para reemplazar una salida, coloca `--permitir-sobrescritura` antes del script. Esa opción nunca permite sobrescribir una entrada. La comprobación es preventiva, no aísla el programa: las opciones desconocidas, los directorios y las escrituras internas requieren sus propias validaciones. Las herramientas que la integran pueden usar `scripts/archivos_seguros.py` para validar y escribir de forma atómica.

- Aplicar [references/perfiles-editoriales.md](../../editor-en-jefe/references/perfiles-editoriales.md) para la precedencia entre encargo, protocolo, norma y perfil. Registrar preferencias en la ficha existente del proyecto; no replicar reglas numéricas en cada skill.
- Con Kitchenham activo, su protocolo gobierna búsqueda, selección, calidad, extracción y síntesis. No activar protocolos o conteos PRISMA desde un apoyo editorial. Una enmienda debe quedar documentada.
- Con PRISMA activo, distinguir el método de conducción de la guía de reporte. Activar `$revision-sistematica-prisma` para PRISMA 2020 y sus extensiones; no presentarlo como sustituto de Kitchenham u otro método disciplinar.
- Para contribuciones o autoría, activar `$gestor-contribuciones-autoria`: CRediT describe tareas, la política del destino decide elegibilidad y responsabilidad, y JATS/Crossref/DataCite/ORCID u otros formatos solo representan metadatos.
- Cuando una tesis, libro o artículo presente resultados comprobables, activar `$verificador-resultados-investigacion` antes de consolidar su interpretación. Sus controles reproducibles detectan errores e inconsistencias, pero no certifican por sí solos la validez metodológica o disciplinar.
- Proteger datos, citas textuales, transcripciones, DOI, URLs, referencias, tablas, fórmulas y código. No inventar evidencia ni completar una extensión con relleno.
- Automatizar solo operaciones deterministas reutilizables. Mantener tema, contenido del libro y preferencias autorales en datos o en el manuscrito, nunca como párrafos fijos de un programa general.
- Los inventarios, coincidencias léxicas y métricas son señales para revisión. No certifican coherencia científica, respaldo de una cita, autoría humana ni calidad editorial.
- La instrucción del usuario delimita la intervención: un diagnóstico no autoriza reescritura; una corrección de formato no autoriza cambiar fuentes o método.

### Ruta de trabajo

Para preparar un libro completo, sigue [producción editorial integrada](../../editor-en-jefe/references/produccion-editorial-eficiente.md): aplica controles durante la redacción, reutiliza la evidencia y realiza una revisión global al cierre. Solo afirma que hubo ahorro si se midieron los tokens totales y la calidad se mantuvo. Simplificar carpetas o reducir llamadas no basta para demostrarlo.

El archivo de contexto es opcional. Si no está disponible, usa el encargo, el manuscrito, el índice y las decisiones ya tomadas. Completa solo los supuestos indispensables y regístralos en la planificación cuando corresponda. No exijas ni crees un archivo de contexto como condición para avanzar. Pregunta únicamente por decisiones que puedan cambiar sustancialmente el resultado y no sea posible inferir. Los controles de coherencia, separación entre instrucciones y contenido, y presentación se aplican con o sin ese archivo.

Cuando se reciba un contexto maestro, ficha editorial o documento de tipo de obra, aplicar primero [interpretación del contexto editorial](../../editor-en-jefe/references/interpretacion-contexto-editorial.md). Separar estructura publicable, instrucciones de desarrollo y controles de calidad. Entregar esa separación al planificador y a las skills de redacción y revisión; ninguna debe convertir una lista de instrucciones en el índice por defecto.

Leer todas sus secciones y mantener una matriz de requisitos con origen, ámbito, destino y evidencia. Incluir propósito, identidad, alcance, objetivos, lector, enfoque, convenciones, recursos, proceso y resultado esperado. Transmitir también la jerarquía y presentación acordadas a redacción y preentrega; el checklist final no sustituye la comprobación del contexto completo.

1. **Situar el producto.** Tesis que seguirá siendo tesis: constructor de tesis. Cambio de tesis a libro: convertidor. Artículo: IMRyD. Revisión Kitchenham: su skill metodológica. Revisión que debe reportarse con PRISMA: skill PRISMA y método de conducción declarado por separado.
2. **Preparar insumos si hace falta.** Para archivos largos, usar preprocesamiento y mapas de secciones. Si se necesita un inventario mecánico, activar auditor documental. Leer los pasajes necesarios para juzgar el contenido.
3. **Planificar.** Elegir con el planificador una estructura proporcional; crear carpetas cuando hagan falta. La estructura completa y su inicializador son opcionales. Respetar las carpetas de proyectos existentes y protocolos.
4. **Investigar y redactar.** Resolver problema, objetivos, evidencia y método antes de pulir estilo. Seleccionar las skills de fuentes, marco teórico y redacción pertinentes.
5. **Revisar.** Verificar los resultados relevantes antes de fijar discusión y conclusiones; registrar cada hallazgo y reabrir todos los derivados afectados por una corrección. Comprobar además coherencia interna, continuidad entre capítulos y terminología según el alcance; referencias, ecuaciones y recursos visuales cuando existan. Si la obra requiere declaración de contribuciones o decisión de autoría, resolverla con la política del destino y `$gestor-contribuciones-autoria` antes de la entrega.
6. **Cerrar estilo y entrega.** Confirmar que la prosa redactada o reescrita se haya revisado con [$humanizador](../../humanizador/SKILL.md). Si quedan problemas concretos de naturalidad o voz, revisar los pasajes afectados. A continuación, corregir la ortotipografía y redactar el resumen. En libros que deban pasar admisibilidad, preparar front matter, aplicar un perfil BKCI declarado o documentar la autorización prepublicación, activar `$gestor-control-editorial-libros`. Si el libro requiere identidad visual y composición profesional en Word, activar `$disenador-maquetador-word`; cerrar con `$maquetacion-academica-preentrega` para comprobar requisitos y entrega.
7. **Responder observaciones.** Abrir una nueva ronda trazable con la skill correspondiente, sin repetir fases ya resueltas.

No ejecutar todas las etapas por rutina. Tras una edición sustancial, revisar únicamente lo que pudo verse afectado: por ejemplo, referencias y conclusiones si se cambió el argumento.

En libros con estructura canónica, leer al inicio y actualizar al cierre de una intervención sustantiva `01_planificacion_editorial/03_registro_editorial.md`. Debe resumir decisiones vigentes, estado de capítulos, requisitos/controles y la próxima acción, con enlaces o rutas a la evidencia. No crear ni exigir este registro para tareas breves, proyectos existentes que no lo usen o encargos sin estructura de libro.

### Entregables y recursos

Usar la estructura de `$planificador-obra-academica` para libros. Conservar originales, borradores, fuentes activas/descartadas y entregables en sus destinos; documentar equivalencias en proyectos existentes.

Para diseñar un libro profesional en Word, usar `$disenador-maquetador-word`: sistema visual, estilos, secciones, navegación, composición resistente al reflujo e inspección de páginas. El entregable principal continúa siendo el DOCX editable; una representación temporal en PDF puede usarse para revisar, pero no se entrega por defecto.

Usar después `$maquetacion-academica-preentrega` para verificar requisitos académicos o institucionales, limpieza y condiciones de entrega. Puede producir el DOCX inicial desde Markdown cuando sea necesario, pero no sustituye la dirección visual del libro ni debe deshacerla con valores genéricos.

Las imágenes y tablas deben aportar comprensión. La skill de imágenes gobierna procedencia, licencias y generación; la de tablas/figuras gobierna integración, títulos, numeración, llamadas y notas. No duplicar recursos por cuotas ni presentar ilustraciones como evidencia.

Cuando la obra contenga ecuaciones, activar `$gestor-ecuaciones-academicas` para preservar significado, notación, unidades, numeración, referencias y editabilidad. El auditor mecánico de esa skill no certifica equivalencia algebraica ni validez científica; la maquetación final gobierna su integración y revisión visual en Word/PDF.

Cuando un libro técnico incluya código, comandos, configuraciones o salidas de consola como contenido de lectura, activar `$gestor-codigo-tecnico-editorial`. Esa skill decide su presentación y trazabilidad; no sustituye la revisión técnica, de seguridad o de licencias del software.

Cuando deban identificarse autores, colaboradores, traductores, responsables de datos o desarrolladores, usar `$gestor-contribuciones-autoria`. No inferir autoría por cargo, número de roles CRediT u orden histórico; conservar confirmación, política aplicada y mapeo técnico.

Cuando un libro necesite control de admisibilidad, selección de front matter, preparación opcional para Book Citation Index o control técnico posterior a la aceptación, usar `$gestor-control-editorial-libros`. La transformación de una tesis continúa bajo `$convertidor-tesis-a-libro`; BKCI solo se activa como destino explícito y nunca se presenta como garantía de selección.

Cuando existan resultados cuantitativos o cualitativos susceptibles de comprobación, usar `$verificador-resultados-investigacion`. Mantener fuentes intactas, separar comprobación mecánica de revisión metodológica, producir un informe individual por hallazgo y no aplicar correcciones sin autorización y reverificación.

Si llega un reporte de similitud/IA, usar humanización para interpretarlo con cautela y revisar prosa propia de forma selectiva. No perseguir porcentajes ni alterar contenido protegido para modificar una puntuación.

### Recursos bajo demanda

- Para preparar un equipo, usar `scripts/instalar_requisitos.py`: comprueba e instala el conjunto completo de PDF/Word, imágenes, gráficos y mantenimiento desde un requirements plano, en el Python actual (3.12+), reutilizando paquetes compatibles. El aislamiento es opcional con `--entorno RUTA`; `--comprobar` diagnostica sin escribir. Funciona en Windows, Linux y macOS; no instala Python ni herramientas externas. No fuerza instalaciones sobre un Python protegido por el sistema. Ejecutarlo cuando el encargo requiera preparar dependencias, no durante cada tarea editorial. Consultar [portabilidad](../../editor-en-jefe/references/portabilidad.md#instalador-de-requerimientos).

- Para mantenimiento, `scripts/validar_coleccion.py` reúne estructura, pruebas, dependencias y comparación de copias. Consultar [validación unificada](../../editor-en-jefe/references/portabilidad.md#validación-unificada). No instala ni sincroniza archivos y no presenta pruebas omitidas como aprobación.
- Para publicar o actualizar el catálogo del repositorio, `scripts/generar_documentacion_skills.py` crea una ficha Markdown por cada skill visible a partir de su frontmatter, secciones y recursos reales. Requiere `--overwrite` para actualizar un destino existente y excluye entornos, cachés y bytecode.
- [references/portabilidad.md](../../editor-en-jefe/references/portabilidad.md): ejecución, Python y pruebas.
- [references/perfiles-editoriales.md](../../editor-en-jefe/references/perfiles-editoriales.md): políticas y formato del proyecto.
- [references/mapa-responsabilidades.md](../../editor-en-jefe/references/mapa-responsabilidades.md): selección de especialidades.
- [references/ruta-de-trabajo.md](../../editor-en-jefe/references/ruta-de-trabajo.md) y [references/diagnostico-por-etapa.md](../../editor-en-jefe/references/diagnostico-por-etapa.md): orientación adicional por etapa.
- [references/migracion-27-skills.md](../../editor-en-jefe/references/migracion-27-skills.md): equivalencias y recuperación tras la fusión; solo para mantenimiento.
- [references/auditoria-automatizacion.md](../../editor-en-jefe/references/auditoria-automatizacion.md): registro histórico, no certificado de validez vigente.

### Cierre

En obras gobernadas por un contexto, contrastar el índice y los encabezados reales con la estructura publicable acordada. Revisar la cobertura de las instrucciones dentro del desarrollo y registrar los controles de calidad con evidencia, pendientes y conflictos fuera del manuscrito. Una exportación correcta no demuestra que esta separación se haya respetado.

Verificar que se atendió el encargo, las fuentes y datos conservan trazabilidad, el método no cambió por una skill auxiliar y las comprobaciones corresponden al producto entregado. Comunicar pendientes reales y límites de la validación.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/archivos_seguros.py`](../../editor-en-jefe/scripts/archivos_seguros.py) | Validación y publicación de archivos sin sobrescritura implícita. |
| [`scripts/ejecutar.py`](../../editor-en-jefe/scripts/ejecutar.py) | Ejecutar las herramientas de esta colección en Linux, Windows o macOS. |
| [`scripts/generar_documentacion_skills.py`](../../editor-en-jefe/scripts/generar_documentacion_skills.py) | Genera fichas Markdown navegables para una colección de skills. |
| [`scripts/instalar_requisitos.py`](../../editor-en-jefe/scripts/instalar_requisitos.py) | Preparar dependencias en el Python actual; entorno virtual opcional en los tres sistemas. |
| [`scripts/preparar_runtime_portable.py`](../../editor-en-jefe/scripts/preparar_runtime_portable.py) | Descargar y empaquetar intérpretes Python standalone por plataforma. |
| [`scripts/requirements-mantenimiento.txt`](../../editor-en-jefe/scripts/requirements-mantenimiento.txt) | Dependencias Python fijadas para esta herramienta. |
| [`scripts/requirements.txt`](../../editor-en-jefe/scripts/requirements.txt) | Dependencias Python fijadas para esta herramienta. |
| [`scripts/validar_coleccion.py`](../../editor-en-jefe/scripts/validar_coleccion.py) | Validar estructura, pruebas, dependencias y copias sin instalar ni sincronizar. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/auditoria-automatizacion.md`](../../editor-en-jefe/references/auditoria-automatizacion.md) | Auditoria de automatizacion de skills |
| [`references/diagnostico-por-etapa.md`](../../editor-en-jefe/references/diagnostico-por-etapa.md) | Diagnostico por etapa |
| [`references/interpretacion-contexto-editorial.md`](../../editor-en-jefe/references/interpretacion-contexto-editorial.md) | Interpretación del contexto editorial |
| [`references/mapa-responsabilidades.md`](../../editor-en-jefe/references/mapa-responsabilidades.md) | Mapa de responsabilidades |
| [`references/migracion-27-skills.md`](../../editor-en-jefe/references/migracion-27-skills.md) | Reorganización de la colección: 29 a 27 skills |
| [`references/perfiles-editoriales.md`](../../editor-en-jefe/references/perfiles-editoriales.md) | Perfil del proyecto y precedencia |
| [`references/portabilidad.md`](../../editor-en-jefe/references/portabilidad.md) | Ejecución en Linux, Windows y macOS |
| [`references/produccion-editorial-eficiente.md`](../../editor-en-jefe/references/produccion-editorial-eficiente.md) | Producción editorial integrada |
| [`references/ruta-de-trabajo.md`](../../editor-en-jefe/references/ruta-de-trabajo.md) | Ruta de trabajo |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_flujos_seguros.py`](../../editor-en-jefe/tests/test_flujos_seguros.py) | Recurso auxiliar: Test flujos seguros. |
| [`tests/test_generar_documentacion.py`](../../editor-en-jefe/tests/test_generar_documentacion.py) | Pruebas funcionales del generador de documentación de skills. |
| [`tests/test_informes_seguros.py`](../../editor-en-jefe/tests/test_informes_seguros.py) | Regresiones de conservación al invocar los informes sin el lanzador. |
| [`tests/test_instalar_requisitos.py`](../../editor-en-jefe/tests/test_instalar_requisitos.py) | Recurso auxiliar: Test instalar requisitos. |
| [`tests/test_portabilidad.py`](../../editor-en-jefe/tests/test_portabilidad.py) | Pruebas ejecutables en Linux, Windows y macOS, sin descargas. |
| [`tests/test_publicacion_stream.py`](../../editor-en-jefe/tests/test_publicacion_stream.py) | Recurso auxiliar: Test publicacion stream. |
| [`tests/test_registros_seguros.py`](../../editor-en-jefe/tests/test_registros_seguros.py) | Recurso auxiliar: Test registros seguros. |
| [`tests/test_runtime_portable_assets.py`](../../editor-en-jefe/tests/test_runtime_portable_assets.py) | Recurso auxiliar: Test runtime portable assets. |
| [`tests/test_runtime_portable_bundle.py`](../../editor-en-jefe/tests/test_runtime_portable_bundle.py) | Recurso auxiliar: Test runtime portable bundle. |
| [`tests/test_salidas_restantes.py`](../../editor-en-jefe/tests/test_salidas_restantes.py) | Recurso auxiliar: Test salidas restantes. |
| [`tests/test_seguridad.py`](../../editor-en-jefe/tests/test_seguridad.py) | Recurso auxiliar: Test seguridad. |
| [`tests/test_validar_coleccion.py`](../../editor-en-jefe/tests/test_validar_coleccion.py) | Recurso auxiliar: Test validar coleccion. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../editor-en-jefe/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`editor-en-jefe/SKILL.md`](../../editor-en-jefe/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.

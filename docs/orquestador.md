# Editor en jefe

`editor-en-jefe` coordina encargos que pasan por varias etapas. Úsalo si todavía necesitas identificar qué especialidad corresponde o si un cambio de fondo puede afectar las citas, los resultados o el documento final.

## Responsabilidad

Para elegir qué skills intervienen, el orquestador parte del producto que se quiere entregar, el estado del manuscrito y los materiales disponibles. El método y la norma acotan el trabajo de cada especialista. Las revisiones cerradas se reutilizan mientras sigan vigentes, y el método de investigación prevalece sobre las herramientas auxiliares.

## Cuándo usarlo

- Desarrollo o revisión integral de una tesis, libro o artículo.
- Conversión de tesis a libro.
- Preentrega de un manuscrito con referencias, tablas, imágenes o ecuaciones.
- Diagnóstico de un proyecto académico sin una ruta de trabajo definida.
- Coordinación de varias skills con límites y entregables distintos.

Si solo necesitas normalizar una bibliografía IEEE o auditar ecuaciones, invoca la skill que resuelve esa tarea.

## Mapa de especialidades

| Área | Skills |
| --- | --- |
| Preparación y arquitectura | [`planificador-obra-academica`](skills/planificador-obra-academica.md), [`preprocesador-documentos`](skills/preprocesador-documentos.md), [`auditor-documental-academico`](skills/auditor-documental-academico.md) |
| Tesis y libros | [`constructor-tesis-academica`](skills/constructor-tesis-academica.md), [`convertidor-tesis-a-libro`](skills/convertidor-tesis-a-libro.md), [`gestor-continuidad-libro`](skills/gestor-continuidad-libro.md), [`gestor-marco-teorico-estado-del-arte`](skills/gestor-marco-teorico-estado-del-arte.md) |
| Artículos y revisiones | [`explorador-temas-articulos`](skills/explorador-temas-articulos.md), [`redaccion-articulo-cientifico-imryd`](skills/redaccion-articulo-cientifico-imryd.md), [`auditor-articulo-imryd`](skills/auditor-articulo-imryd.md), [`revision-sistematica-kitchenham`](skills/revision-sistematica-kitchenham.md), [`revision-sistematica-prisma`](skills/revision-sistematica-prisma.md) |
| Evidencia y bibliografía | [`verificador-resultados-investigacion`](skills/verificador-resultados-investigacion.md), [`gestor-referencias-academicas`](skills/gestor-referencias-academicas.md), [`automatizador-referencias`](skills/automatizador-referencias.md), [`revisor-citas-consistencia-bibliografica`](skills/revisor-citas-consistencia-bibliografica.md), [`ajustes-editoriales-bibliograficos`](skills/ajustes-editoriales-bibliograficos.md), [`filtro-editoriales-depredadoras`](skills/filtro-editoriales-depredadoras.md) |
| Redacción y revisión | [`gestor-redaccion-latinoamerica`](skills/gestor-redaccion-latinoamerica.md), [`humanizador`](skills/humanizador.md), [`correccion-estilo-ortotipografica`](skills/correccion-estilo-ortotipografica.md), [`auditor-coherencia-argumentativa`](skills/auditor-coherencia-argumentativa.md), [`normalizador-terminologia-glosario`](skills/normalizador-terminologia-glosario.md), [`revisor-resumen-abstract-palabras-clave`](skills/revisor-resumen-abstract-palabras-clave.md), [`respondedor-observaciones-academicas`](skills/respondedor-observaciones-academicas.md) |
| Recursos técnicos | [`gestor-tablas-figuras-pies`](skills/gestor-tablas-figuras-pies.md), [`gestor-imagenes-academicas-libros`](skills/gestor-imagenes-academicas-libros.md), [`gestor-ecuaciones-academicas`](skills/gestor-ecuaciones-academicas.md), [`gestor-codigo-tecnico-editorial`](skills/gestor-codigo-tecnico-editorial.md) |
| Cierre editorial | [`gestor-contribuciones-autoria`](skills/gestor-contribuciones-autoria.md), [`gestor-control-editorial-libros`](skills/gestor-control-editorial-libros.md), [`disenador-maquetador-word`](skills/disenador-maquetador-word.md), [`maquetacion-academica-preentrega`](skills/maquetacion-academica-preentrega.md) |

Consulta las fichas para conocer los materiales que necesita cada skill y lo que entrega. Si dos especialidades parecen cubrir el mismo problema, revisa el alcance de cada una. [Mapa de responsabilidades](../editor-en-jefe/references/mapa-responsabilidades.md).

## Flujo de decisión

1. Identifica si el encargo es una tesis, un libro, un artículo o una revisión sistemática. En una revisión, distingue la ruta Kitchenham de los requisitos de reporte PRISMA y, si se usa PRISMA, declara además el método de conducción.
2. Los documentos largos pueden preprocesarse o inventariarse para localizar los pasajes relevantes antes de leerlos en detalle.
3. Define la estructura y los entregables que corresponden al producto.
4. Desarrolla cada sección con evidencia trazable. Si el producto es un libro, trabaja por capítulos completos. Revisa el respaldo y el argumento a medida que avanzas, y aplica `$humanizador` a la prosa redactada o reescrita que ya tenga sustento. [Guía del humanizador](skills/humanizador.md).
5. Comprueba resultados, registra o resuelve los hallazgos y revisa la discusión y las conclusiones si cambian los datos. Al leer el manuscrito en conjunto, comprueba continuidad, terminología, referencias, ecuaciones y recursos visuales. Aplica la política de contribuciones y autoría antes del cierre. [Verificación de resultados](../verificador-resultados-investigacion/SKILL.md).
6. Documenta la admisibilidad, el front matter, la preparación BKCI o la autorización prepublicación cuando el libro lo requiera. Si necesita diseño profesional, utiliza `disenador-maquetador-word` y comprueba los requisitos de entrega con `maquetacion-academica-preentrega`. Valida el OOXML y revisa el documento en Microsoft Word u otro motor autorizado expresamente. El flujo prescinde de LibreOffice. Entrega los controles y pendientes por separado. Si persisten bloqueos, identifica el manuscrito como borrador. [Control editorial de libros](skills/gestor-control-editorial-libros.md).
7. Responde las observaciones con una ronda trazable y vuelve únicamente a las fases afectadas.

## Reglas operativas

- Si el encargo es un diagnóstico, documenta los hallazgos y conserva el manuscrito.
- Durante la revisión de estilo, respeta las convenciones del género, la disciplina y la publicación. Las restricciones narrativas se aplican a pasajes de ficción. Si persisten problemas de voz o naturalidad, vuelve sobre los pasajes afectados. [Restricciones generales y narrativas](skills/writing-prohibitions.md) y [restricciones de no ficción](skills/nonfiction-writing-prohibitions.md).
- Protege las citas, los datos, los DOI, las fórmulas, las tablas, el código y las transcripciones.
- Usa las señales y los inventarios de los scripts para orientar la revisión. La coherencia científica y la suficiencia de la evidencia requieren juicio disciplinar.
- [`verificador-resultados-investigacion`](../verificador-resultados-investigacion/SKILL.md) separa control mecánico, revisión metodológica e interpretación; conserva fuentes y deja un informe individual por hallazgo antes de cualquier corrección autorizada.
- Kitchenham gobierna completamente las revisiones sistemáticas de ingeniería de software cuando está activo.
- [`revision-sistematica-prisma`](../revision-sistematica-prisma/SKILL.md) gobierna PRISMA 2020, sus extensiones, el flujo y la lista de comprobación; el método de conducción debe declararse por separado y no se mezcla con Kitchenham por defecto.
- [`disenador-maquetador-word`](../disenador-maquetador-word/SKILL.md) gobierna la identidad visual, los estilos y la composición editable de libros en Word; la preentrega conserva ese diseño y verifica los requisitos finales.
- [`gestor-contribuciones-autoria`](../gestor-contribuciones-autoria/SKILL.md) selecciona CRediT y perfiles especializados, separa contribución de autoría y prepara el mapeo al esquema técnico del destino.
- [`gestor-control-editorial-libros`](../gestor-control-editorial-libros/SKILL.md) separa admisibilidad y prepublicación, selecciona front matter y aplica BKCI solo como perfil editorial declarado.
- El perfil institucional o editorial prevalece sobre valores genéricos cuando ha sido suministrado y no contradice el método.
- Cada script especializado permanece dentro de su skill; `scripts/ejecutar.py` es el lanzador transversal.
- La [política de producción editorial eficiente](../editor-en-jefe/references/produccion-editorial-eficiente.md) exige preservar calidad y medir el consumo total antes de afirmar ahorros.
- Crea las carpetas que requiera el encargo. El inicializador completo es opcional. El flujo funciona sin SQLite, embeddings ni una implementación RAG.

## Ejemplos

```text
Usa $editor-en-jefe para revisar este libro desde el diagnóstico hasta la preentrega y detente ante cualquier decisión metodológica no documentada.
```

```text
Usa $editor-en-jefe para convertir esta tesis en un libro, conservar la evidencia y coordinar referencias, imágenes, ecuaciones y Word final.
```

```text
Usa $editor-en-jefe para identificar qué falta antes de enviar este artículo a la revista indicada.
```

```text
Usa $revision-sistematica-prisma para auditar este protocolo, las búsquedas, el flujo de selección y la lista PRISMA 2020 sin inventar artefactos faltantes.
```

```text
Usa $gestor-contribuciones-autoria para documentar quién hizo qué, aplicar la política de autoría de la revista y preparar los roles para JATS y Crossref.
```

```text
Usa $gestor-control-editorial-libros para seleccionar el front matter y documentar los controles pendientes antes de publicar este libro.
```

```text
Usa $verificador-resultados-investigacion para comprobar estos resultados, explicar cada discrepancia y corregir solo lo autorizado con una segunda verificación.
```

## Mantenimiento

Las utilidades del orquestador están en `editor-en-jefe/scripts/`.

- `scripts/ejecutar.py`: valida colisiones comunes y lanza scripts especializados.
- `scripts/validar_coleccion.py`: comprueba estructura, pruebas, dependencias y sincronización.
- `scripts/generar_documentacion_skills.py`: regenera el catálogo y las fichas; no modifica los README generales.
- `scripts/instalar_requisitos.py`: comprueba o instala las dependencias fijadas.
- `scripts/preparar_runtime_portable.py`: prepara intérpretes y wheels opcionales para distribución separada.

Las instrucciones que rigen la ejecución se mantienen en el archivo de la skill. [`SKILL.md` de Editor en jefe](../editor-en-jefe/SKILL.md).
